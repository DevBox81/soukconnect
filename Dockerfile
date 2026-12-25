FROM python:3.15-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY soukconnect/ soukconnect/
COPY donnees/ donnees/
COPY web/ web/
USER 1000
EXPOSE 8000
CMD ["uvicorn", "soukconnect.api:app", "--host", "0.0.0.0", "--port", "8000"]