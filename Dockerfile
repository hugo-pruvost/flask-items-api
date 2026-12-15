# Environnement Python
FROM python:3.14-slim

WORKDIR /app

# Installation des dépendances
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copie du code de l'API
COPY app.py .

# Port de l'application
EXPOSE 5000

# Démarrage de l'application Flask
CMD ["python", "app.py"]