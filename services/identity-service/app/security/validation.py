from fastapi import Request
from fastapi.exceptions import RequestValidationError
from fastapi.routing import APIRoute
from starlette.responses import JSONResponse, Response


class PrivateInputRoute(APIRoute):
    """Return validation locations and messages without echoing credentials."""

    def get_route_handler(self):
        handler = super().get_route_handler()

        async def validate(request: Request) -> Response:
            try:
                return await handler(request)
            except RequestValidationError as exc:
                detail = [
                    {key: error[key] for key in ("loc", "type", "msg")}
                    for error in exc.errors()
                ]
                return JSONResponse(
                    status_code=422,
                    content={"detail": detail},
                    headers={"Cache-Control": "no-store"},
                )

        return validate
