FROM python:3.9

# Установить рабочую директорию
WORKDIR /app

# Копировать файлы
COPY ./requirements.txt /app/requirements.txt

# Установить зависимости
RUN pip install --no-cache-dir -r requirements.txt

# Копировать код
COPY . .

# Указать команду запуска
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]
