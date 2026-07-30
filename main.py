from fastapi import FastAPI

app = FastAPI()


@app.get("/", summary="Root", description="Returns API information and available endpoints")
def root():
    return {
        "name": "Task API",
        "version": "1.0",
        "endpoints": ["/tasks"],
    }


@app.get("/health", summary="Health check", description="Returns the health status of the API")
def health():
    return {"status": "ok"}
