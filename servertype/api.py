from typing import List
from ninja import Router

from .models import ServerMethods
from .schemas import ServertypeSchema

router = Router()

@router.get('servertype/',response=List[ServertypeSchema])
def list_servertype_Data(request):
    servertype_data = ServerMethods.objects.all()
    return servertype_data