FROM python:3.13-slim AS build
WORKDIR /app

RUN python -m pip install --no-cache-dir poetry==2.5.2 \
    && python -m venv /opt/venv
ENV VIRTUAL_ENV=/opt/venv \
    PATH="/opt/venv/bin:${PATH}" \
    POETRY_NO_INTERACTION=1

COPY pyproject.toml poetry.lock README.md ./
RUN poetry install --only main --no-root
COPY src/ src/
RUN poetry build --format wheel \
    && python -m pip install --no-cache-dir --no-deps dist/*.whl

FROM python:3.13-slim
COPY --from=build /opt/venv /opt/venv
ENV PATH="/opt/venv/bin:${PATH}" \
    PYTHONUNBUFFERED=1
USER 10001:10001
ENTRYPOINT ["lab8"]
CMD ["--help"]
