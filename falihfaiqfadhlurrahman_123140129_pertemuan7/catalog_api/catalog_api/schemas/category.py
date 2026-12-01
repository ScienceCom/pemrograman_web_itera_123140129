from marshmallow import Schema, fields, validate


class CategorySummarySchema(Schema):
    """Schema ringkas kategori untuk ditampilkan di dalam relasi Product."""

    id = fields.Integer(dump_only=True)
    name = fields.String(dump_only=True)


class CategorySchema(Schema):
    """Schema validasi dan serialisasi Category."""

    id = fields.Integer(dump_only=True)
    name = fields.String(required=True, validate=validate.Length(min=2, max=100))
    description = fields.String(validate=validate.Length(max=500), allow_none=True)
    is_active = fields.Boolean(dump_default=True)
    created_at = fields.DateTime(dump_only=True)
    updated_at = fields.DateTime(dump_only=True)


class CategoryCreateSchema(CategorySchema):
    """Schema khusus pembuatan Category baru."""
    pass


class CategoryUpdateSchema(Schema):
    """Schema pembaruan parsial Category."""

    name = fields.String(validate=validate.Length(min=2, max=100))
    description = fields.String(validate=validate.Length(max=500), allow_none=True)
    is_active = fields.Boolean()