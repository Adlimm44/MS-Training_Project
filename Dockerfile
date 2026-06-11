FROM python:3.11-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

COPY seed.sh /seed.sh
RUN chmod +x /seed.sh

CMD ["/bin/bash", "-c", "/seed.sh & uvicorn app.main:app --host 0.0.0.0 --port 8000 --reload"]