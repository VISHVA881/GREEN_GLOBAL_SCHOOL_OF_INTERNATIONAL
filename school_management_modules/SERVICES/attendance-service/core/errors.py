from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse
from sqlalchemy.exc import DBAPIError, IntegrityError

CHECK_ERRORS = (3819, 4025)  # CHECK constraint failed (MySQL, MariaDB)


def add_error_handlers(app: FastAPI):
    @app.exception_handler(DBAPIError)
    def database_error(request: Request, exc: DBAPIError):
        code = exc.orig.args[0] if exc.orig is not None and exc.orig.args else None
        if code in CHECK_ERRORS:
            return JSONResponse({"detail": "A value breaks a table rule"}, status_code=400)
        if isinstance(exc, IntegrityError):
            return JSONResponse(
                {"detail": "Duplicate value, missing related record, or record is in use"},
                status_code=409,
            )
        raise exc
