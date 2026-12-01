import transaction
from pyramid.paster import get_appsettings, setup_logging
from sqlalchemy import engine_from_config
from ..models import get_database_url, get_session_factory, get_tm_session
from ..models.category import Category
from ..models.product import Product


def main():
    config_uri = 'development.ini'
    setup_logging(config_uri)
    settings = get_appsettings(config_uri)
    settings['sqlalchemy.url'] = get_database_url()

    engine = engine_from_config(settings, 'sqlalchemy.')
    session_factory = get_session_factory(engine)

    with transaction.manager:
        dbsession = get_tm_session(session_factory, transaction.manager)

        # 1. Seed Categories
        cat_elektronik = dbsession.query(Category).filter_by(name='Elektronik').first()
        if not cat_elektronik:
            cat_elektronik = Category(
                name='Elektronik',
                description='Perangkat komputer, laptop, dan gadget',
                is_active=True,
            )
            dbsession.add(cat_elektronik)

        cat_aksesoris = dbsession.query(Category).filter_by(name='Aksesoris').first()
        if not cat_aksesoris:
            cat_aksesoris = Category(
                name='Aksesoris',
                description='Periferal pendukung dan aksesoris meja kerja',
                is_active=True,
            )
            dbsession.add(cat_aksesoris)

        dbsession.flush()

        # 2. Seed Products yang berelasi dengan Category
        seed_products = [
            Product(
                name='Laptop ThinkPad X1',
                description='Laptop bisnis ringan performa tinggi',
                price=18500000.0,
                sku='ELK-1001',
                stock=10,
                category_id=cat_elektronik.id,
                is_active=True,
            ),
            Product(
                name='Mechanical Keyboard 75%',
                description='Keyboard mekanikal wireless hot-swappable',
                price=950000.0,
                sku='AKS-2001',
                stock=25,
                category_id=cat_aksesoris.id,
                is_active=True,
            ),
        ]

        for item in seed_products:
            if not dbsession.query(Product).filter_by(sku=item.sku).first():
                dbsession.add(item)

        print('Seeding data Categories dan Products berhasil!')


if __name__ == '__main__':
    main()