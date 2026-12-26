"""V3 models shared by synchronous resources, asynchronous resources and callbacks."""

from pydantic import BaseModel, ConfigDict, ValidationError, model_validator

from ..exceptions import ResponseError


class Response(BaseModel):
    """Keep new platform fields while enforcing declared wire types."""

    model_config = ConfigDict(
        strict=True, extra="allow", defer_build=True, hide_input_in_errors=True
    )

    def __repr_args__(self):
        """Avoid formatting decrypted names, IDs or sensitive response content."""
        return []

    @model_validator(mode="before")
    @classmethod
    def _check_fields(cls, data):
        from ..core.validation import check_response_fields

        if isinstance(data, dict) and cls is not Response:
            check_response_fields(cls.__name__, data)
        return data


def parse_response(name: str, data: dict) -> Response:
    """Parse an authenticated platform object using its declared result type."""
    from . import responses

    try:
        model = getattr(responses, name)
        if not issubclass(model, Response):
            raise TypeError
        return model.model_validate(data)
    except (ValidationError, AttributeError, TypeError):
        raise ResponseError(f"invalid {name} response") from None
