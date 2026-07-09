from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse
from starlette import status


async def unhandled_exception_handler(request: Request, exc: Exception) -> JSONResponse:
    _ = request, exc
    return JSONResponse(
        status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
        content={"detail": "Internal server error"},
    )


def register_exception_handlers(app: FastAPI) -> None:
    app.add_exception_handler(Exception, unhandled_exception_handler)
