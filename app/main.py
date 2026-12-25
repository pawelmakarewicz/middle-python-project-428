from fastapi import FastAPI


def create_app() -> FastAPI:
    app = FastAPI(title="Flight Booking API")

    @app.head("/api/health", include_in_schema=False)
    @app.get("/api/health")
    async def health() -> dict[str, str]:
        return {"status": "ok"}

    return app
