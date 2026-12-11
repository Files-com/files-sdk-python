# AutomationFormFillerPreview

## Example AutomationFormFillerPreview Object

The API sends each `AutomationFormFillerPreview` record as JSON, such as:

```json
{
  "id": 1,
  "workspace_id": 1,
  "mode": "example",
  "status": "example",
  "format": "example",
  "fields": [
    "example"
  ],
  "error": {
    "key": "example value"
  },
  "preview_url": "example",
  "created_at": "2000-01-01T01:00:00Z"
}
```

* `id` (int64): Form Filler inspection or preview ID.
* `workspace_id` (int64): Workspace ID. `0` means the default workspace.
* `mode` (string): Operation: inspect or preview.
* `status` (string): Status: pending, processing, completed, or failed.
* `format` (string): Template format: docx, xlsx, or pdf.
* `fields` (array(object)): Placeholders and block tags with their document locations, or named PDF fields with their types, options, and maximum text lengths.
* `error` (object): Failure type and message.
* `preview_url` (string): Signed PDF preview URL valid for ten minutes.
* `created_at` (date-time): Creation time. Records and generated files expire after 24 hours.
* `template_file` (string): DOCX, XLSX, or PDF template file path.
* `mapping_script` (string): TransformScript mapping script. Required for PDF templates.
* `flatten_pdf` (boolean): Flatten filled PDF fields.
* `shrink_pdf_text` (boolean): Automatically size PDF text fields to fit their values.

The functions below use the module's settings. Each is also a method of a client's
`client.automation_form_filler_preview` resource, such as
`client.automation_form_filler_preview.find(...)`,
which uses that client's configuration instead.


---

## Show Automation Form Filler Preview

```python
files_sdk.automation_form_filler_preview.find(id)
```

### Parameters

* `id` (int64): Required - Automation Form Filler Preview ID.


---

## Create Automation Form Filler Preview

```python
files_sdk.automation_form_filler_preview.create({
  "mode": "example",
  "template_file": "template_file",
  "flatten_pdf": False,
  "shrink_pdf_text": False
})
```

### Parameters

* `mode` (string): Required - Operation: inspect or preview.
* `template_file` (string): Required - DOCX, XLSX, or PDF template file path.
* `mapping_script` (string): TransformScript mapping script. Required for PDF templates.
* `flatten_pdf` (boolean): Flatten filled PDF fields.
* `shrink_pdf_text` (boolean): Automatically size PDF text fields to fit their values.
