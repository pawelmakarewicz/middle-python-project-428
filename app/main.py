from fastapi import FastAPI


def create_app() -> FastAPI:
    """Собирает и возвращает приложение.

    TODO:
    - GET /api/health отвечает 200 и телом {"status": "ok"};
    - HEAD /api/health отвечает тем же кодом, но без тела;
    - хелсчек не зависит ни от базы, ни от собранного фронтенда.
    """
    raise NotImplementedError
