import google.generativeai as genai
from django.conf import settings
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from django.views.decorators.http import require_POST
import json
from .models import Product

def get_product_context():
    """
    Retrieves active products and formats them as context for the AI.
    """
    products = Product.objects.filter(active=True)
    context = "Você é um assistente virtual da Élite Store. Você deve ajudar os clientes com informações sobre os produtos. "
    context += "Aqui estão os produtos disponíveis:\n\n"

    for product in products:
        context += f"Produto: {product.name}\n"
        context += f"Preço: R$ {product.price}\n"
        context += f"Categoria: {product.category.name}\n"
        context += f"Descrição: {product.description}\n"
        context += "---\n"

    return context

@csrf_exempt
@require_POST
def chat_api(request):
    try:
        data = json.loads(request.body)
        user_message = data.get('message', '')

        if not user_message:
            return JsonResponse({'error': 'Mensagem vazia'}, status=400)

        # Configure Gemini
        if not settings.GOOGLE_API_KEY:
             return JsonResponse({'response': 'Desculpe, o chat está temporariamente indisponível (chave de API não configurada).'}, status=200)

        genai.configure(api_key=settings.GOOGLE_API_KEY)

        # Build prompt with context
        context = get_product_context()
        model = genai.GenerativeModel('gemini-pro')

        chat = model.start_chat(history=[])

        prompt = f"{context}\n\nCliente: {user_message}\nAssistente:"

        response = chat.send_message(prompt)

        return JsonResponse({'response': response.text})

    except Exception as e:
        return JsonResponse({'error': str(e)}, status=500)
