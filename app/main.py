from fastapi import FastAPI
from app.routes import router
from app.database import async_session_maker, init_db
import asyncio

app = FastAPI(title="Wallet API", version="1.0.0")

# --- Инициализация БД (ОДИН РАЗ при старте) ---
# Если init_db() создает таблицы (create_all), это допустимо для теста.
# Но лучше вынести это в отдельный скрипт или entrypoint в docker-compose.
@app.on_event("startup")
async def startup_event():
    print("🚀 Starting application...")
    try:
        # Для теста оставляем вызов здесь, но без циклов и retry-логики.
        # Если база не готова, приложение упадет — это правильный сигнал для Docker.
        await init_db()
        print("✅ Database initialized successfully.")
    except Exception as e:
        print(f"❌ Critical error during DB initialization: {e}")
        # В реальном проекте здесь можно поднять флаг, что приложение не готово
        raise e

@app.on_event("shutdown")
async def shutdown_event():
    # Закрываем пул соединений, если нужно
    # await async_session_maker.close() 
    print("🛑 Application shutting down...")

# Подключаем роуты
app.include_router(router)
