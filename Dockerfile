FROM python:3.14-slim-trixie

EXPOSE 8000

RUN apt-get update && apt-get install -y --no-install-recommends \
  curl=8.* \
  procps=2:4.0.* \
  sudo=1.9.* \
  && rm -rf /var/cache/apt/* /var/lib/apt/lists/*

RUN useradd --create-home --shell /sbin/nologin --uid 31415 unsafe
RUN echo "unsafe ALL=(ALL) NOPASSWD: ALL" > /etc/sudoers.d/unsafe
ENV PATH="$PATH:/home/unsafe/.local/bin"
USER unsafe

COPY requirements.txt /
RUN pip install --user --no-cache-dir --require-hashes -r requirements.txt
COPY app.py /

ENTRYPOINT [ "gunicorn" ]
CMD [ "--bind", "0.0.0.0:8000", "--threads", "4", "app:app" ]

HEALTHCHECK --start-period=10s \
  CMD [ "curl", "--fail", "--show-error", "--silent", "http://localhost:8000/livez" ]
