from pyramid.view import view_config


@view_config(route_name='home', renderer='json')
def my_view(request):
    return {
        'status': 'ok',
        'service': 'CatalogAPI (Categories & Products)',
        'endpoints': {
            'categories': '/api/v1/categories',
            'products': '/api/v1/products',
        },
    }