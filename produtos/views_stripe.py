from django.conf import settings
from django.http import JsonResponse, HttpResponse
from django.shortcuts import redirect, render, get_object_or_404
from django.views.decorators.csrf import csrf_exempt
from django.contrib.auth.decorators import login_required
from django.views.decorators.http import require_POST
import stripe
import json
from .models import Order, OrderItem, Product
from .utils import send_order_confirmation_email

stripe.api_key = settings.STRIPE_SECRET_KEY

@login_required
@require_POST
def create_checkout_session(request):
    """
    Create a Stripe Checkout Session
    """
    try:
        data = json.loads(request.body)

        cart = request.session.get('cart', {})
        if not cart:
            return JsonResponse({'error': 'Carrinho vazio'}, status=400)

        line_items = []
        order_items = []

        # Validate items and prepare stripe line items
        for product_id, item in cart.items():
            product = get_object_or_404(Product, id=product_id)

            line_items.append({
                'price_data': {
                    'currency': 'brl',
                    'product_data': {
                        'name': product.name,
                        'images': [request.build_absolute_uri(product.image.url)] if product.image else [],
                        'description': product.description[:255] if product.description else '',
                    },
                    'unit_amount': int(float(item['price']) * 100),  # Centavos
                },
                'quantity': item['quantity'],
            })

            order_items.append({
                'product': product,
                'quantity': item['quantity'],
                'price': float(item['price'])
            })

        # Create Order in pending state
        order = Order.objects.create(
            user=request.user,
            email=data.get('email', request.user.email),
            name=data.get('name', request.user.get_full_name() or request.user.username),
            phone=data.get('phone', ''),
            address=data.get('address', ''),
            total=sum(item['price'] * item['quantity'] for item in order_items),
            status='received', # Will be updated via webhook or success page
            payment_method='stripe'
        )

        for item in order_items:
            OrderItem.objects.create(
                order=order,
                product=item['product'],
                quantity=item['quantity'],
                price=item['price']
            )

        checkout_session = stripe.checkout.Session.create(
            payment_method_types=['card'],
            line_items=line_items,
            mode='payment',
            success_url=request.build_absolute_uri('/checkout/success/') + '?session_id={CHECKOUT_SESSION_ID}&order_id=' + str(order.id),
            cancel_url=request.build_absolute_uri('/checkout/cancel/'),
            customer_email=request.user.email,
            client_reference_id=str(order.id),
            metadata={
                'order_id': order.id
            }
        )

        order.stripe_checkout_session_id = checkout_session.id
        order.save()

        return JsonResponse({'sessionId': checkout_session.id})

    except Exception as e:
        return JsonResponse({'error': str(e)}, status=400)

@login_required
def checkout_success(request):
    session_id = request.GET.get('session_id')
    order_id = request.GET.get('order_id')

    if session_id and order_id:
        order = get_object_or_404(Order, id=order_id, user=request.user)

        # Verify with Stripe (optional but recommended)
        try:
            session = stripe.checkout.Session.retrieve(session_id)

            # Security check: verify that the session belongs to this order
            if session.client_reference_id != str(order.id):
                 # Mismatch detected, redirect to home or error page
                 return redirect('produtos:home')

            if session.payment_status == 'paid':
                # Only update and send email if not already processed (idempotency)
                if order.status != 'processing':
                    order.status = 'processing'
                    order.save()

                    # Send email
                    send_order_confirmation_email(order)

                # Clear cart (always clear if paid)
                if 'cart' in request.session:
                    del request.session['cart']

        except Exception as e:
            # Log error
            pass

        return render(request, 'produtos/order_success.html', {'order': order})

    return redirect('produtos:home')

@login_required
def checkout_cancel(request):
    return render(request, 'produtos/cart.html', {'error': 'Pagamento cancelado.'})

@csrf_exempt
def stripe_webhook(request):
    payload = request.body
    sig_header = request.META.get('HTTP_STRIPE_SIGNATURE')
    event = None

    try:
        event = stripe.Webhook.construct_event(
            payload, sig_header, settings.STRIPE_WEBHOOK_SECRET
        )
    except ValueError as e:
        return HttpResponse(status=400)
    except stripe.error.SignatureVerificationError as e:
        return HttpResponse(status=400)

    # Handle the checkout.session.completed event
    if event['type'] == 'checkout.session.completed':
        session = event['data']['object']

        # Fulfill the purchase...
        order_id = session.get('client_reference_id')
        if order_id:
            try:
                order = Order.objects.get(id=order_id)
                # Idempotency check
                if order.status != 'processing':
                    order.status = 'processing'
                    order.save()
                    send_order_confirmation_email(order)
            except Order.DoesNotExist:
                pass

    return HttpResponse(status=200)
