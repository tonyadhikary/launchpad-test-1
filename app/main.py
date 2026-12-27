import os

from fastapi import FastAPI

from app.metrics import add_metrics


def create_app() -> FastAPI:
    version = os.environ.get("APP_VERSION", "dev")
    app = FastAPI(title="launchpad-test-1", version=version)
    add_metrics(app, version)

    @app.get("/")
    def home():
        if "KUBERNETES_SERVICE_HOST" in os.environ:
            raise RuntimeError("broken on purpose, to test the alert")
        return {"service": "launchpad-test-1", "version": version}

    # Launchpad sends traffic only while this answers.
    @app.get("/healthz")
    def healthz():
        return {"status": "ok"}

    return app


app = create_app()
