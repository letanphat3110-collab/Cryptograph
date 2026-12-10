FROM python:3.12-slim
WORKDIR /app
COPY src/ .
RUN pip install --no-cache-dir -r requirements.txt \
 && useradd -m ctf
COPY flag.txt /flag.txt
RUN chmod 444 /flag.txt
USER ctf
EXPOSE 5000
CMD ["python", "app.py"]
