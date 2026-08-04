.PHONY: help backend-install backend-run backend-test backend-lint \
        frontend-install frontend-run frontend-test frontend-build \
        seed up down

help:
	@echo "Targets:"
	@echo "  backend-install   Install backend deps into a venv"
	@echo "  backend-run       Run the FastAPI dev server"
	@echo "  backend-test      Run backend pytest suite"
	@echo "  backend-lint      Ruff lint the backend"
	@echo "  seed              Seed the exercise catalogue"
	@echo "  frontend-install  Install frontend deps"
	@echo "  frontend-run      Run the Vite dev server"
	@echo "  frontend-test     Run frontend Vitest suite"
	@echo "  frontend-build    Production build of the frontend"
	@echo "  up / down         Start / stop the docker-compose stack"

backend-install:
	cd backend && python -m venv .venv && . .venv/bin/activate && pip install -e ".[dev]"

backend-run:
	cd backend && . .venv/bin/activate && uvicorn app.main:app --reload

backend-test:
	cd backend && . .venv/bin/activate && pytest

backend-lint:
	cd backend && . .venv/bin/activate && ruff check .

seed:
	cd backend && . .venv/bin/activate && python -m app.seed

frontend-install:
	cd frontend && npm install

frontend-run:
	cd frontend && npm run dev

frontend-test:
	cd frontend && npm run test

frontend-build:
	cd frontend && npm run build

up:
	docker compose up --build

down:
	docker compose down
