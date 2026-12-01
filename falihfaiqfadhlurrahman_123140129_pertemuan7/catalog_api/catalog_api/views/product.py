from marshmallow import ValidationError
from pyramid.view import view_config
from pyramid.httpexceptions import HTTPNotFound, HTTPBadRequest, HTTPNoContent
from ..services.category import CategoryService
from ..services.product import ProductService
from ..schemas.product import (
    ProductSchema,
    ProductCreateSchema,
    ProductUpdateSchema,
)


@view_config(route_name='api_v1.products', request_method='GET', renderer='json')
def get_products(request):
    category_param = request.params.get('category_id')
    category_id = int(category_param) if category_param and category_param.isdigit() else None
    products = ProductService.get_all_products(request.dbsession, category_id=category_id)
    return ProductSchema(many=True).dump(products)


@view_config(route_name='api_v1.products', request_method='POST', renderer='json')
def create_product(request):
    try:
        payload = request.json_body
    except ValueError:
        raise HTTPBadRequest(json={'errors': {'body': ['Invalid JSON payload']}})

    try:
        product_data = ProductCreateSchema().load(payload)
    except ValidationError as err:
        raise HTTPBadRequest(json={'errors': err.messages})

    # Validasi keberadaan relasi Category aktif
    category = CategoryService.get_category_by_id(
        request.dbsession, product_data['category_id']
    )
    if not category or not category.is_active:
        raise HTTPBadRequest(
            json={'errors': {'category_id': ['Category does not exist or is inactive']}}
        )

    # Validasi keunikan SKU
    if ProductService.get_product_by_sku(request.dbsession, product_data['sku']):
        raise HTTPBadRequest(
            json={'errors': {'sku': ['Product with this SKU already exists']}}
        )

    product = ProductService.create_product(request.dbsession, product_data)
    request.response.status = 201
    return ProductSchema().dump(product)


@view_config(route_name='api_v1.product', request_method='GET', renderer='json')
def get_product(request):
    product_id = int(request.matchdict['id'])
    product = ProductService.get_product_by_id(request.dbsession, product_id)
    if not product or not product.is_active:
        raise HTTPNotFound(json={'errors': {'id': ['Product not found']}})
    return ProductSchema().dump(product)


@view_config(route_name='api_v1.product', request_method='PUT', renderer='json')
def update_product(request):
    product_id = int(request.matchdict['id'])
    product = ProductService.get_product_by_id(request.dbsession, product_id)
    if not product or not product.is_active:
        raise HTTPNotFound(json={'errors': {'id': ['Product not found']}})

    try:
        payload = request.json_body
    except ValueError:
        raise HTTPBadRequest(json={'errors': {'body': ['Invalid JSON payload']}})

    try:
        update_data = ProductUpdateSchema().load(payload)
    except ValidationError as err:
        raise HTTPBadRequest(json={'errors': err.messages})

    if 'category_id' in update_data:
        category = CategoryService.get_category_by_id(
            request.dbsession, update_data['category_id']
        )
        if not category or not category.is_active:
            raise HTTPBadRequest(
                json={'errors': {'category_id': ['Category does not exist or is inactive']}}
            )

    updated_product = ProductService.update_product(
        request.dbsession, product, update_data
    )
    return ProductSchema().dump(updated_product)


@view_config(route_name='api_v1.product', request_method='DELETE')
def delete_product(request):
    product_id = int(request.matchdict['id'])
    product = ProductService.get_product_by_id(request.dbsession, product_id)
    if not product or not product.is_active:
        raise HTTPNotFound(json={'errors': {'id': ['Product not found']}})

    ProductService.delete_product(request.dbsession, product)
    return HTTPNoContent()