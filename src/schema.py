from pydantic import BaseModel, conlist

class Transaction(BaseModel):
    features: conlist(float, min_length=30, max_length=30)