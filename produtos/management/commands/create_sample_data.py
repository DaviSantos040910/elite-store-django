from django.core.management.base import BaseCommand
from produtos.models import Category, Brand, Product
from decimal import Decimal


class Command(BaseCommand):
    help = 'Create sample data for the e-commerce'

    def handle(self, *args, **options):
        self.stdout.write('Creating sample data...')

        # Create Categories
        categories_data = [
            {'name': 'Roupas Femininas', 'slug': 'roupas-femininas'},
            {'name': 'Roupas Masculinas', 'slug': 'roupas-masculinas'},
            {'name': 'Calçados', 'slug': 'calcados'},
            {'name': 'Acessórios', 'slug': 'acessorios'},
            {'name': 'Bolsas', 'slug': 'bolsas'},
            {'name': 'Perfumes', 'slug': 'perfumes'},
        ]

        for cat_data in categories_data:
            category, created = Category.objects.get_or_create(**cat_data)
            if created:
                self.stdout.write(f'Created category: {category.name}')

        # Create Brands
        brands_data = [
            {'name': 'C&A', 'slug': 'ca'},
            {'name': 'Nike', 'slug': 'nike'},
            {'name': 'Adidas', 'slug': 'adidas'},
            {'name': 'Zara', 'slug': 'zara'},
            {'name': 'H&M', 'slug': 'hm'},
            {'name': 'Renner', 'slug': 'renner'},
        ]

        for brand_data in brands_data:
            brand, created = Brand.objects.get_or_create(**brand_data)
            if created:
                self.stdout.write(f'Created brand: {brand.name}')

        # Create Products
        products_data = [
            {
                'name': 'Camiseta Básica Feminina',
                'slug': 'camiseta-basica-feminina',
                'description': 'Camiseta básica de algodão, confortável e versátil para o dia a dia.',
                'price': Decimal('29.90'),
                'category': Category.objects.get(slug='roupas-femininas'),
                'brand': Brand.objects.get(slug='ca'),
                'featured': True,
                'active': True,
            },
            {
                'name': 'Jeans Skinny Masculino',
                'slug': 'jeans-skinny-masculino',
                'description': 'Calça jeans skinny masculina, corte moderno e ajustado.',
                'price': Decimal('89.90'),
                'category': Category.objects.get(slug='roupas-masculinas'),
                'brand': Brand.objects.get(slug='ca'),
                'featured': True,
                'active': True,
            },
            {
                'name': 'Tênis Esportivo Nike',
                'slug': 'tenis-esportivo-nike',
                'description': 'Tênis esportivo Nike para corrida e atividades físicas.',
                'price': Decimal('299.90'),
                'category': Category.objects.get(slug='calcados'),
                'brand': Brand.objects.get(slug='nike'),
                'featured': True,
                'active': True,
            },
            {
                'name': 'Bolsa Feminina Elegante',
                'slug': 'bolsa-feminina-elegante',
                'description': 'Bolsa feminina elegante para ocasiões especiais.',
                'price': Decimal('159.90'),
                'category': Category.objects.get(slug='bolsas'),
                'brand': Brand.objects.get(slug='zara'),
                'featured': True,
                'active': True,
            },
            {
                'name': 'Vestido Floral Feminino',
                'slug': 'vestido-floral-feminino',
                'description': 'Vestido floral feminino, perfeito para o verão.',
                'price': Decimal('79.90'),
                'category': Category.objects.get(slug='roupas-femininas'),
                'brand': Brand.objects.get(slug='hm'),
                'featured': True,
                'active': True,
            },
            {
                'name': 'Camisa Social Masculina',
                'slug': 'camisa-social-masculina',
                'description': 'Camisa social masculina para ocasiões formais.',
                'price': Decimal('69.90'),
                'category': Category.objects.get(slug='roupas-masculinas'),
                'brand': Brand.objects.get(slug='renner'),
                'featured': True,
                'active': True,
            },
            {
                'name': 'Óculos de Sol Unissex',
                'slug': 'oculos-de-sol-unissex',
                'description': 'Óculos de sol unissex com proteção UV.',
                'price': Decimal('49.90'),
                'category': Category.objects.get(slug='acessorios'),
                'brand': Brand.objects.get(slug='ca'),
                'featured': True,
                'active': True,
            },
            {
                'name': 'Perfume Feminino Floral',
                'slug': 'perfume-feminino-floral',
                'description': 'Perfume feminino com fragrância floral suave.',
                'price': Decimal('129.90'),
                'category': Category.objects.get(slug='perfumes'),
                'brand': Brand.objects.get(slug='ca'),
                'featured': True,
                'active': True,
            },
            # Additional non-featured products
            {
                'name': 'Shorts Jeans Feminino',
                'slug': 'shorts-jeans-feminino',
                'description': 'Shorts jeans feminino para o verão.',
                'price': Decimal('39.90'),
                'category': Category.objects.get(slug='roupas-femininas'),
                'brand': Brand.objects.get(slug='ca'),
                'featured': False,
                'active': True,
            },
            {
                'name': 'Polo Masculina',
                'slug': 'polo-masculina',
                'description': 'Camisa polo masculina casual.',
                'price': Decimal('49.90'),
                'category': Category.objects.get(slug='roupas-masculinas'),
                'brand': Brand.objects.get(slug='ca'),
                'featured': False,
                'active': True,
            },
            {
                'name': 'Sandália Feminina',
                'slug': 'sandalia-feminina',
                'description': 'Sandália feminina confortável.',
                'price': Decimal('59.90'),
                'category': Category.objects.get(slug='calcados'),
                'brand': Brand.objects.get(slug='ca'),
                'featured': False,
                'active': True,
            },
            {
                'name': 'Carteira Masculina',
                'slug': 'carteira-masculina',
                'description': 'Carteira masculina de couro.',
                'price': Decimal('79.90'),
                'category': Category.objects.get(slug='acessorios'),
                'brand': Brand.objects.get(slug='ca'),
                'featured': False,
                'active': True,
            },
        ]

        for product_data in products_data:
            product, created = Product.objects.get_or_create(
                slug=product_data['slug'],
                defaults=product_data
            )
            if created:
                self.stdout.write(f'Created product: {product.name}')

        self.stdout.write(
            self.style.SUCCESS('Successfully created sample data!')
        )
