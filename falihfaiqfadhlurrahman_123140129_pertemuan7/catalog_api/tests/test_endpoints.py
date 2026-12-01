def test_category_crud_endpoints(testapp):
    """Menguji seluruh operasi CRUD endpoint /api/v1/categories."""
    # 1. POST Create Category
    res_create = testapp.post_json(
        '/api/v1/categories',
        {'name': 'Perangkat Jaringan', 'description': 'Router dan Switch'},
        status=201,
    )
    cat_id = res_create.json['id']
    assert res_create.json['name'] == 'Perangkat Jaringan'

    # 2. GET All Categories
    res_list = testapp.get('/api/v1/categories', status=200)
    assert any(c['id'] == cat_id for c in res_list.json)

    # 3. GET Detail Category
    res_detail = testapp.get(f'/api/v1/categories/{cat_id}', status=200)
    assert res_detail.json['description'] == 'Router dan Switch'

    # 4. PUT Update Category
    res_update = testapp.put_json(
        f'/api/v1/categories/{cat_id}',
        {'description': 'Router, Switch, dan Access Point'},
        status=200,
    )
    assert res_update.json['description'] == 'Router, Switch, dan Access Point'

    # 5. DELETE Soft Delete Category
    testapp.delete(f'/api/v1/categories/{cat_id}', status=204)
    testapp.get(f'/api/v1/categories/{cat_id}', status=404)


def test_product_crud_and_relation_endpoints(testapp):
    """Menguji CRUD endpoint /api/v1/products beserta relasi category_id & validasi."""
    # Siapkan Category induk
    cat_res = testapp.post_json(
        '/api/v1/categories',
        {'name': 'Audio', 'description': 'Headset dan Speaker'},
        status=201,
    )
    category_id = cat_res.json['id']

    # 1. POST Create Product yang terhubung ke Category
    prod_res = testapp.post_json(
        '/api/v1/products',
        {
            'name': 'Headset Wireless ANC',
            'description': 'Noise cancelling over-ear',
            'price': 1250000.0,
            'sku': 'AUD-9001',
            'stock': 15,
            'category_id': category_id,
        },
        status=201,
    )
    prod_id = prod_res.json['id']
    assert prod_res.json['category']['id'] == category_id
    assert prod_res.json['category']['name'] == 'Audio'

    # 2. Validasi Marshmallow & Relasi (harga negatif & category_id tidak ada -> 400)
    testapp.post_json(
        '/api/v1/products',
        {
            'name': 'Produk Invalid',
            'price': -5000,
            'sku': 'INV-001',
            'category_id': 99999,
        },
        status=400,
    )

    # 3. GET Detail & PUT Update Product
    testapp.get(f'/api/v1/products/{prod_id}', status=200)
    upd_res = testapp.put_json(
        f'/api/v1/products/{prod_id}',
        {'price': 1150000.0, 'stock': 12},
        status=200,
    )
    assert upd_res.json['price'] == 1150000.0
    assert upd_res.json['stock'] == 12

    # 4. DELETE Soft Delete Product
    testapp.delete(f'/api/v1/products/{prod_id}', status=204)
    testapp.get(f'/api/v1/products/{prod_id}', status=404)