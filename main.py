from fastapi import FastAPI # pyright: ignore[reportMissingImports]

app = FastAPI(title="ERP Routing Module")

@app.get("/health")
def health_check():
    return {"status": "ok"}