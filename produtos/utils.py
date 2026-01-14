from django.core.mail import send_mail
from django.conf import settings
from django.template.loader import render_to_string
import logging

logger = logging.getLogger(__name__)

def send_order_confirmation_email(order):
    """
    Sends an order confirmation email to the user.
    """
    try:
        subject = f'Confirmação do Pedido #{order.id} - Élite Store'

        # Simple text content for now, ideally use HTML template
        message = f"""
        Olá {order.name},

        Obrigado por comprar na Élite Store!

        Seu pedido #{order.id} foi recebido e está sendo processado.

        Detalhes do pedido:
        Total: R$ {order.total}
        Status: {order.get_status_display()}

        Nós te avisaremos quando ele for enviado.

        Atenciosamente,
        Equipe Élite Store
        """

        html_message = render_to_string('produtos/emails/order_confirmation.html', {'order': order})

        send_mail(
            subject,
            message,
            settings.DEFAULT_FROM_EMAIL,
            [order.email],
            fail_silently=False,
            html_message=html_message
        )
        logger.info(f"Order confirmation email sent to {order.email}")
    except Exception as e:
        logger.error(f"Failed to send order confirmation email: {e}")
