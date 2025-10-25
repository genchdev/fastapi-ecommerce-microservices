from fastapi import FastAPI
from app.api.v1.health import router as health_router


app = FastAPI(title="Auth Service")


# Подключаем роутеры
app.include_router(health_router, prefix="/api/v1")


# Запуск сервера
# if __name__ == "__main__":
#     import uvicorn
#     uvicorn.run("main:app", host="0.0.0.0", port=8000)