from typing import List
from ninja import Router

from .models import ApplyStateMethods
from .schemas import ApplyStateSchema

router = Router()

@router.get('applystate/',response=List[ApplyStateSchema])
def list_applystate_Data(request):
    applystate_data = ApplyStateMethods.objects.all()
    return applystate_data