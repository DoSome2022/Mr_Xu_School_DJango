from typing import List

from ninja import Router

from .models import PaymentMethods
from .schemas import PaymentMethodsSchema

router = Router()

@router.get("paymentmethods/",response=List[PaymentMethodsSchema])
def list_paymentmethods_Data(request):
    payment_methods = PaymentMethods.objects.all()

    return payment_methods