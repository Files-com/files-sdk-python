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


class AutomationFormFillerPreview:
    """A automation form filler preview record from the Files.com API.

    An attribute the API did not send is None.

    Attributes:
        id: int64 - Form Filler inspection or preview ID.
        workspace_id: int64 - Workspace ID. `0` means the default workspace.
        mode: string - Operation: inspect or preview.
        status: string - Status: pending, processing, completed, or failed.
        format: string - Template format: docx, xlsx, or pdf.
        fields: array(object) - Placeholders and block tags with their document locations, or named PDF fields with their types, options, and maximum text lengths.
        error: object - Failure type and message.
        preview_url: string - Signed PDF preview URL valid for ten minutes.
        created_at: date-time - Creation time. Records and generated files expire after 24 hours.
        template_file: string - DOCX, XLSX, or PDF template file path.
        mapping_script: string - TransformScript mapping script. Required for PDF templates.
        flatten_pdf: boolean - Flatten filled PDF fields.
        shrink_pdf_text: boolean - Automatically size PDF text fields to fit their values.
    """

    default_attributes = {
        "id": None,  # int64 - Form Filler inspection or preview ID.
        "workspace_id": None,  # int64 - Workspace ID. `0` means the default workspace.
        "mode": None,  # string - Operation: inspect or preview.
        "status": None,  # string - Status: pending, processing, completed, or failed.
        "format": None,  # string - Template format: docx, xlsx, or pdf.
        "fields": None,  # array(object) - Placeholders and block tags with their document locations, or named PDF fields with their types, options, and maximum text lengths.
        "error": None,  # object - Failure type and message.
        "preview_url": None,  # string - Signed PDF preview URL valid for ten minutes.
        "created_at": None,  # date-time - Creation time. Records and generated files expire after 24 hours.
        "template_file": None,  # string - DOCX, XLSX, or PDF template file path.
        "mapping_script": None,  # string - TransformScript mapping script. Required for PDF templates.
        "flatten_pdf": None,  # boolean - Flatten filled PDF fields.
        "shrink_pdf_text": None,  # boolean - Automatically size PDF text fields to fit their values.
    }

    # Declared for type checkers and editors: the type the API sends each
    # attribute as, or None. set_attributes stores each value as given,
    # converting only decimals, so a value a caller sets can differ.
    id: int | None
    workspace_id: int | None
    mode: str | None
    status: str | None
    format: str | None
    fields: builtins.list[dict[str, Any]] | None
    error: dict[str, Any] | None
    preview_url: str | None
    created_at: str | None
    template_file: str | None
    mapping_script: str | None
    flatten_pdf: bool | None
    shrink_pdf_text: bool | None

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
        ) in AutomationFormFillerPreview.default_attributes.items():
            value = attributes.get(attribute, default_value)
            setattr(self, attribute, value)

    def get_attributes(self):
        attrs = {
            k: getattr(self, k, None)
            for k in AutomationFormFillerPreview.default_attributes
            if getattr(self, k, None) is not None
        }
        return attrs

    def _scope(self):
        if self._context is not None:
            return self._context
        return LegacyScope(self.options)

    def save(self) -> None:
        """Create this object on the server, taking in place the record it
        returns. One that already has an id cannot be updated, and raises
        NotImplementedError."""
        if hasattr(self, "id") and self.id:
            raise NotImplementedError(
                "The AutomationFormFillerPreview object doesn't support updates."
            )
        else:
            new_obj = AutomationFormFillerPreviewResource(
                self._scope()
            ).create(self.get_attributes())
            self.set_attributes(new_obj.get_attributes())
            self._context = new_obj._context


class AutomationFormFillerPreviewResource:
    """AutomationFormFillerPreview operations that use one client's configuration.

    Get one from a client, such as ``client.automation_form_filler_preview``. Each operation
    takes the same arguments as the module-level function of the same name,
    and its options apply on top of the client's.
    """

    def __init__(self, scope):
        self._scope = scope

    def find(
        self,
        id: int,
        params: dict[str, Any] | None = None,
        options: RequestOptions | Mapping[str, Any] | None = None,
    ) -> AutomationFormFillerPreview:
        """Parameters:
        id (required) - int64 - Automation Form Filler Preview ID.
        """
        return self.__find({"id": id}, params, options)

    def __find(
        self,
        path_values: dict[str, Any],
        params: dict[str, Any] | None,
        options: RequestOptions | Mapping[str, Any] | None,
    ) -> AutomationFormFillerPreview:
        params = copy_params(params, path_values)
        if "id" in params and (
            not isinstance(params["id"], int) or isinstance(params["id"], bool)
        ):
            raise InvalidParameterError("Bad parameter: id must be an int")
        if "id" not in params:
            raise MissingParameterError("Parameter missing: id")
        operation = Operation.start(self._scope, options)
        response = operation.request(
            "GET",
            "/automation_form_filler_previews/" + path_value(params["id"]),
            params,
        )
        return operation.decode_model(response, AutomationFormFillerPreview)

    def get(
        self,
        id: int,
        params: dict[str, Any] | None = None,
        options: RequestOptions | Mapping[str, Any] | None = None,
    ) -> AutomationFormFillerPreview:
        """The same as find()."""
        return self.find(id, params, options)

    def create(
        self,
        params: dict[str, Any] | None = None,
        options: RequestOptions | Mapping[str, Any] | None = None,
    ) -> AutomationFormFillerPreview:
        """Parameters:
        mode (required) - string - Operation: inspect or preview.
        template_file (required) - string - DOCX, XLSX, or PDF template file path.
        mapping_script - string - TransformScript mapping script. Required for PDF templates.
        flatten_pdf - boolean - Flatten filled PDF fields.
        shrink_pdf_text - boolean - Automatically size PDF text fields to fit their values.
        """
        params = copy_params(params)
        if "mode" in params and not isinstance(params["mode"], str):
            raise InvalidParameterError("Bad parameter: mode must be an str")
        if "template_file" in params and not isinstance(
            params["template_file"], str
        ):
            raise InvalidParameterError(
                "Bad parameter: template_file must be an str"
            )
        if "mapping_script" in params and not isinstance(
            params["mapping_script"], str
        ):
            raise InvalidParameterError(
                "Bad parameter: mapping_script must be an str"
            )
        if "flatten_pdf" in params and not isinstance(
            params["flatten_pdf"], bool
        ):
            raise InvalidParameterError(
                "Bad parameter: flatten_pdf must be an bool"
            )
        if "shrink_pdf_text" in params and not isinstance(
            params["shrink_pdf_text"], bool
        ):
            raise InvalidParameterError(
                "Bad parameter: shrink_pdf_text must be an bool"
            )
        if "mode" not in params:
            raise MissingParameterError("Parameter missing: mode")
        if "template_file" not in params:
            raise MissingParameterError("Parameter missing: template_file")
        operation = Operation.start(self._scope, options)
        response = operation.request(
            "POST", "/automation_form_filler_previews", params
        )
        return operation.decode_model(response, AutomationFormFillerPreview)

    def new(
        self,
        attributes: dict[str, Any] | None = None,
        options: RequestOptions | Mapping[str, Any] | None = None,
    ) -> AutomationFormFillerPreview:
        """A new AutomationFormFillerPreview with attributes, not yet saved, whose
        operations use this resource's client."""
        obj = AutomationFormFillerPreview(attributes, options)
        obj._context = self._scope._context_for(options)
        return obj


_legacy_resource = AutomationFormFillerPreviewResource(LEGACY)


def find(
    id: int,
    params: dict[str, Any] | None = None,
    options: RequestOptions | Mapping[str, Any] | None = None,
) -> AutomationFormFillerPreview:
    """Parameters:
    id (required) - int64 - Automation Form Filler Preview ID.
    """
    return _legacy_resource.find(id, params, options)


def get(
    id: int,
    params: dict[str, Any] | None = None,
    options: RequestOptions | Mapping[str, Any] | None = None,
) -> AutomationFormFillerPreview:
    """The same as find()."""
    return _legacy_resource.find(id, params, options)


def create(
    params: dict[str, Any] | None = None,
    options: RequestOptions | Mapping[str, Any] | None = None,
) -> AutomationFormFillerPreview:
    """Parameters:
    mode (required) - string - Operation: inspect or preview.
    template_file (required) - string - DOCX, XLSX, or PDF template file path.
    mapping_script - string - TransformScript mapping script. Required for PDF templates.
    flatten_pdf - boolean - Flatten filled PDF fields.
    shrink_pdf_text - boolean - Automatically size PDF text fields to fit their values.
    """
    return _legacy_resource.create(params, options)


def new(*args, **kwargs) -> AutomationFormFillerPreview:
    return AutomationFormFillerPreview(*args, **kwargs)
