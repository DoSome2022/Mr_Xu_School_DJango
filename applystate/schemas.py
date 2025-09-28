from ninja import Schema

class ApplyStateSchema(Schema):
    id: int
    apply_state: str