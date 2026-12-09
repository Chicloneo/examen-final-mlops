# Imagen del backend (BLOQUE D, TU)

FROM python:3.12-slim

# uv copiado desde su imagen oficial
COPY --from=ghcr.io/astral-sh/uv:0.10 /uv /bin/
ENV UV_PYTHON_DOWNLOADS=never

WORKDIR /app

COPY pyproject.toml uv.lock .python-version ./
COPY . .
RUN uv sync --frozen --no-dev

RUN uv run python -m gimnasio.modelo

EXPOSE 8501
CMD ["uv", "run", "--no-dev", "uvicorn", "app.main:app", \
     "--host", "0.0.0.0", "--port", "8000"]