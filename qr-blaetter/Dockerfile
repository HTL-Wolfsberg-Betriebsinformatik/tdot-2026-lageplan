# Python + Chromium (für den PDF-Druck) in einem Image – lokal muss nichts installiert werden.
# Die Version des Images muss zur playwright-Version in requirements.txt passen.
FROM mcr.microsoft.com/playwright/python:v1.64.1-noble
WORKDIR /repo/qr-blaetter
COPY requirements.txt /tmp/requirements.txt
RUN pip install --no-cache-dir -r /tmp/requirements.txt
ENV HOME=/tmp PYTHONDONTWRITEBYTECODE=1
CMD ["python", "build.py"]
