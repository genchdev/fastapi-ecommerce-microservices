FROM python:3.13.7-slim
WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY services/auth/main.py /app/main.py
ENTRYPOINT [ "python", "main.py"]