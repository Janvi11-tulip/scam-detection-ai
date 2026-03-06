FROM python:3.10

# install system packages
RUN apt-get update && apt-get install -y tesseract-ocr

WORKDIR /app

COPY . .

RUN pip install --no-cache-dir -r requirements.txt

EXPOSE 10000

CMD ["python", "app.py"]