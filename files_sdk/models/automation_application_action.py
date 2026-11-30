import builtins  # noqa: F401
from typing import Any, Mapping  # noqa: F401
from files_sdk.api import (  # noqa: F401
    LEGACY,
    LegacyScope,
    Operation,
    copy_params,
    decode_record,
    path_value,
)
from files_sdk.api_client import unexpected_response_error  # noqa: F401
from files_sdk.context import RequestOptions  # noqa: F401
from files_sdk.error import (  # noqa: F401
    InvalidParameterError,
    MissingParameterError,
    NotImplementedError,
)


class AutomationApplicationAction:
    """A automation application action record from the Files.com API.

    An attribute the API did not send is None.

    Attributes:
        application: AutomationApplication - Application that provides the action.
        key: string - Stable action key within the application.
        name: string - Action display name.
        description: string - What the action does.
        fingerprint: string - Fingerprint of the action contract shown to the author.
        fields: array(object) - Normalized input fields.
        output: object - Normalized output schema.
        origins: array(string) - HTTPS origins supported by this action.
        authentication: array(object) - Authentication types accepted by this action.
    """

    default_attributes = {
        "application": None,  # AutomationApplication - Application that provides the action.
        "key": None,  # string - Stable action key within the application.
        "name": None,  # string - Action display name.
        "description": None,  # string - What the action does.
        "fingerprint": None,  # string - Fingerprint of the action contract shown to the author.
        "fields": None,  # array(object) - Normalized input fields.
        "output": None,  # object - Normalized output schema.
        "origins": None,  # array(string) - HTTPS origins supported by this action.
        "authentication": None,  # array(object) - Authentication types accepted by this action.
    }

    # Declared for type checkers and editors: the type the API sends each
    # attribute as, or None. set_attributes stores each value as given,
    # converting only decimals, so a value a caller sets can differ.
    application: dict[str, Any] | None
    key: str | None
    name: str | None
    description: str | None
    fingerprint: str | None
    fields: builtins.list[dict[str, Any]] | None
    output: dict[str, Any] | None
    origins: builtins.list[str] | None
    authentication: builtins.list[dict[str, Any]] | None

    # The client and settings this object's operations use: those of the
    # operation or client that made it, or the module's when it starts an
    # operation if neither did.
    _context: Any = None

    def __init__(self, attributes=None, options=None):
        if not isinstance(attributes, dict):
            attributes = {}
        if not isinstance(options, dict):
            options = {}
        self.set_attributes(attributes)
        self.options = dict(options)

    def set_attributes(self, attributes):
        for (
            attribute,
            default_value,
        ) in AutomationApplicationAction.default_attributes.items():
            value = attributes.get(attribute, default_value)
            setattr(self, attribute, value)

    def get_attributes(self):
        attrs = {
            k: getattr(self, k, None)
            for k in AutomationApplicationAction.default_attributes
            if getattr(self, k, None) is not None
        }
        return attrs

    def _scope(self):
        if self._context is not None:
            return self._context
        return LegacyScope(self.options)


def new(*args, **kwargs) -> AutomationApplicationAction:
    return AutomationApplicationAction(*args, **kwargs)
