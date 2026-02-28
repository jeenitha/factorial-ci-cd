FROM python:3.11-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY app.py .

# We don't use ENTRYPOINT because we want to pass different numbers
CMD ["python", "app.py"]