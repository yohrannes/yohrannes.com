FROM cgr.dev/chainguard/python:latest-dev@sha256:4c61dd87ad071360d0e20300b582792acdf241620ca7ff2e94d9906ef783fb98 AS dev
LABEL maintainer="yohrannes@gmail.com"
WORKDIR /app

RUN python -m venv venv
ENV PATH="/app/venv/bin:$PATH"
COPY requirements.txt /app/requirements.txt
RUN pip install --no-cache-dir -r /app/requirements.txt
COPY app.py healthcheck.py /app/
COPY static /app/static
COPY templates /app/templates
COPY fonts /app/fonts

FROM cgr.dev/chainguard/python:latest@sha256:7a4e243d92ce8af16120ca813b7ce38df49cc2c1c1e90d7a605b32a7c12f9146

WORKDIR /app
ENV PATH="/app/venv/bin:$PATH"
ENV PYTHONUNBUFFERED=1
ENV DEBUG=False
ENV PORT=5000

COPY --from=dev /app/app.py /app/app.py
COPY --from=dev /app/healthcheck.py /app/healthcheck.py
COPY --from=dev /app/venv /app/venv
COPY --from=dev /app/static /app/static
COPY --from=dev /app/templates /app/templates
COPY --from=dev /app/fonts /app/fonts

EXPOSE 5000

ENTRYPOINT ["gunicorn", "--worker-class", "gthread", "--workers", "1", "--threads", "4", "--timeout", "30", "--bind", "0.0.0.0:5000", "app:app"]
HEALTHCHECK --interval=30s --timeout=5s --start-period=10s --retries=3 CMD ["python3", "/app/healthcheck.py"]
