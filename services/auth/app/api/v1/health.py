from fastapi import APIRouter


router = APIRouter()

# Статус сервера
@router.get("/health")
def get_health():
    return {
        "status": "ok"
    }


