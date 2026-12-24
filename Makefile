.PHONY: install build start lint test

install:
	uv sync
	npm ci

build:
	mkdir -p public
	rm -rf public/assets public/index.html
	cp -R node_modules/@hexlet/python-flight-booking-frontend/dist/. public/

start:
	uv run uvicorn --factory app.main:create_app --host 0.0.0.0 --port $${PORT:-8080}

lint:
	uv run ruff check .
	uv run ruff format --check .

test:
	uv run pytest
