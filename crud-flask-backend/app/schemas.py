from marshmallow import Schema, fields

class UserSchema(Schema):
    id = fields.Int(dump_only=True)
    email = fields.Email(required=True)

class AnalysisSchema(Schema):
    id = fields.Int(dump_only=True)
    user_id = fields.Int()
    filename = fields.Str()
    summary = fields.Str()
    status = fields.Str()