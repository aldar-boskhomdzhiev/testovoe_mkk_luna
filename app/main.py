import uvicorn
from fastapi import FastAPI
from app.api import router as api_router
from fastapi.responses import ORJSONResponse

app = FastAPI(
    title="Organization API",
    default_response_class=ORJSONResponse
)
app.include_router(api_router)

if __name__ == "__main__":
    uvicorn.run("app.main:app", port=8080, reload=True)