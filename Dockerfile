FROM python:3.9-slim

WORKDIR /CB-CTF

RUN pip install flask

COPY main.py /CB-CTF/

RUN useradd -m ctfuser
USER ctfuser

EXPOSE 5000

CMD ["python", "main.py"]