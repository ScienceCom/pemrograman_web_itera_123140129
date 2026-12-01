from marshmallow import Schema, fields, validate
from .category import CategorySummarySchema


class ProductSchema(Schema):
    """Schema validasi masukan dan serialisasi keluaran Product."""

    id = fields.Integer(dump_only=True)
    name = fields.String(required=True, validate=validate.Length(min=2, max=100))
    description = fields.String(validate=validate.Length(max=500), allow_none=True)
    price = fields.Float(required=True, validate=validate.Range(min=0.01))
    sku = fields.String(required=True, validate=validate.Length(min=4, max=50))
    stock = fields.Integer(load_default=0, validate=validate.Range(min=0))
    category_id = fields.Integer(required=True, validate=validate.Range(min=1))
    category = fields.Nested(CategorySummarySchema, dump_only=True)
    is_active = fields.Boolean(dump_default=True)
    created_at = fields.DateTime(dump_only=True)
    updated_at = fields.DateTime(dump_only=True)


class ProductCreateSchema(ProductSchema):
    """Schema khusus pembuatan Product baru."""
    pass


class ProductUpdateSchema(Schema):
    """Schema pembaruan parsial Product (SKU tidak dapat diubah)."""

    name = fields.String(validate=validate.Length(min=2, max=100))
    description = fields.String(validate=validate.Length(max=500), allow_none=True)
    price = fields.Float(validate=validate.Range(min=0.01))
    stock = fields.Integer(validate=validate.Range(min=0))
    category_id = fields.Integer(validate=validate.Range(min=1))
    is_active = fields.Boolean()