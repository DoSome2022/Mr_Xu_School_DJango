from ninja import Schema

class PaymentMethodsSchema(Schema):
    id: int
    payment_method: str