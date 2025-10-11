FROM python:3.14-slim-trixie

EXPOSE 8000

RUN apt-get update && apt-get install -y --no-install-recommends \
  curl \
  sudo \
  && rm -rf /var/cache/apt/* /var/lib/apt/lists/*

RUN useradd --create-home --shell /sbin/nologin unsafe
ENV PATH="$PATH:/home/unsafe/.local/bin"
USER unsafe

COPY requirements.txt /
RUN pip install --user --no-cache-dir --require-hashes -r requirements.txt
COPY app.py /

ENTRYPOINT [ "gunicorn" ]
CMD [ "--bind", "0.0.0.0:8000", "app:app" ]

HEALTHCHECK --interval=2m --timeout=5s \
  CMD [ "curl", "--fail", "http://localhost:8000" ]
