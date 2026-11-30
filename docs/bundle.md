# Bundle

## Example Bundle Object

The API sends each `Bundle` record as JSON, such as:

```json
{
  "code": "abc123",
  "color_left": "#0066a7",
  "color_link": "#d34f5d",
  "color_text": "#0066a7",
  "color_top": "#000000",
  "color_top_text": "#ffffff",
  "url": "https://subdomain.files.com/f/12345678",
  "description": "The public description of the bundle.",
  "expires_at": "2000-01-01T01:00:00Z",
  "password_protected": false,
  "permissions": "read",
  "preview_only": false,
  "require_registration": false,
  "require_share_recipient": false,
  "require_logout": true,
  "clickwrap_body": "[Legal text]",
  "form_field_set": {
    "id": 1,
    "title": "Sample Form Title",
    "require_complete_metadata_capture": false,
    "form_layout": [
      1,
      2,
      3,
      4
    ],
    "form_fields": [
      {
        "id": 1,
        "label": "Sample Label",
        "required": true,
        "help_text": "Help Text",
        "field_type": "text",
        "options_for_select": [
          "red",
          "green",
          "blue"
        ],
        "default_option": "red",
        "form_field_set_id": 1
      }
    ],
    "skip_name": true,
    "skip_email": true,
    "skip_company": true,
    "in_use": true
  },
  "skip_name": true,
  "skip_email": true,
  "start_access_on_date": "2000-01-01T01:00:00Z",
  "skip_company": true,
  "id": 1,
  "bypasses_site_expiration_rules": true,
  "created_at": "2000-01-01T01:00:00Z",
  "deleted": true,
  "deleted_at": "2000-01-01T01:00:00Z",
  "dont_separate_submissions_by_folder": true,
  "effective_expires_at": "2000-01-01T01:00:00Z",
  "max_uses": 1,
  "effective_max_uses": 1,
  "internal_name": "Quarterly reports",
  "note": "The internal note on the bundle.",
  "path_template": "{{name}}_{{ip}}",
  "path_template_time_zone": "Eastern Time (US & Canada)",
  "send_email_receipt_to_uploader": true,
  "snapshot_id": 1,
  "user_id": 1,
  "username": "user",
  "group_id": 1,
  "clickwrap_id": 1,
  "inbox_id": 1,
  "watermark_attachment": {
    "name": "My logo",
    "uri": "https://mysite.files.com/.../my_image.png"
  },
  "watermark_value": {
    "gravity": "SouthWest",
    "max_height_or_width": 20,
    "transparency": 25
  },
  "send_one_time_password_to_recipient_at_registration": true,
  "workspace_id": 1,
  "has_inbox": true,
  "dont_allow_folders_in_uploads": true,
  "requested_upload_slots": [
    {
      "name": "Photo ID"
    }
  ],
  "paths": [
    "file.txt"
  ],
  "bundlepaths": [
    {
      "recursive": true,
      "path": "example"
    }
  ]
}
```

* `code` (string): Bundle code.  This code forms the end part of the Public URL.
* `color_left` (string): Page link and button color
* `color_link` (string): Top bar link color
* `color_text` (string): Page link and button color
* `color_top` (string): Top bar background color
* `color_top_text` (string): Top bar text color
* `url` (string): Public URL of Share Link
* `description` (string): Public description
* `expires_at` (date-time): Explicit Bundle expiration date/time. If not set, the site-wide expiration setting may apply.
* `password_protected` (boolean): Is this bundle password protected?
* `permissions` (string): Permissions that apply to Folders in this Share Link.
* `preview_only` (boolean): 
* `require_registration` (boolean): Show a registration page that captures the downloader's name and email address?
* `require_share_recipient` (boolean): Only allow access to recipients who have explicitly received the share via an email sent through the Files.com UI?
* `require_logout` (boolean): If true, we will hide the 'Remember Me' box on the Bundle registration page, requiring that the user logout and log back in every time they visit the page.
* `clickwrap_body` (string): Legal text that must be agreed to prior to accessing Bundle.
* `form_field_set` (FormFieldSet): Custom Form to use
* `skip_name` (boolean): BundleRegistrations can be saved without providing name?
* `skip_email` (boolean): BundleRegistrations can be saved without providing email?
* `start_access_on_date` (date-time): Date when share will start to be accessible. If `nil` access granted right after create.
* `skip_company` (boolean): BundleRegistrations can be saved without providing company?
* `id` (int64): Bundle ID
* `bypasses_site_expiration_rules` (boolean): If true, this Share Link bypasses site-wide expiration rules. Only site admins may set this.
* `created_at` (date-time): Bundle created at date/time
* `deleted` (boolean): Indicates if the bundle has been deleted.
* `deleted_at` (date-time): Bundle deleted at date/time
* `dont_separate_submissions_by_folder` (boolean): Do not create subfolders for files uploaded to this share. Upload-only Share Links with non-recursive folder access require this to be true. If omitted on create, the API sets it to true for those links. Note: there are subtle security pitfalls with allowing anonymous uploads from multiple users to live in the same folder. We strongly discourage use of this option unless absolutely required.
* `effective_expires_at` (date-time): Read-only expiration date/time, using the explicit expiration or the site-wide setting when applicable. Null when the Share Link does not expire.
* `max_uses` (int64): Visitor limit configured for this Share Link. Null uses the Site-wide cap, if set. The configured limit cannot exceed the Site-wide cap.
* `effective_max_uses` (int64): Read-only visitor limit actually enforced for this Share Link. Uses the lower of the link limit and the Site-wide cap when both are set. Null means unlimited.
* `internal_name` (string): Internal name for identifying this Share Link.
* `note` (string): Bundle internal note
* `path_template` (string): Template for creating submission subfolders. Can use the uploader's name, email address, ip, company, `strftime` directives, and any custom form data.
* `path_template_time_zone` (string): Timezone to use when rendering timestamps in path templates.
* `send_email_receipt_to_uploader` (boolean): Send delivery receipt to the uploader. Note: For writable share only
* `snapshot_id` (int64): ID of the snapshot containing this bundle's contents.
* `user_id` (int64): Bundle creator user ID
* `username` (string): Bundle creator username
* `group_id` (int64): Owning group ID. If set, members of this group can view, edit, and share this Share Link.
* `clickwrap_id` (int64): ID of the clickwrap to use with this bundle.
* `inbox_id` (int64): ID of the associated inbox, if available.
* `watermark_attachment` (Image): Preview watermark image applied to all bundle items.
* `watermark_value` (object): Preview watermark settings applied to all bundle items. Uses the same keys as Behavior.value
* `send_one_time_password_to_recipient_at_registration` (boolean): If true, require_share_recipient bundles will send a one-time password to the recipient when they register. Cannot be enabled if the bundle has a password set.
* `workspace_id` (int64): Workspace ID. `0` means the default workspace.
* `has_inbox` (boolean): Does this bundle have an associated inbox?
* `dont_allow_folders_in_uploads` (boolean): Should folder uploads be prevented?
* `requested_upload_slots` (array(object)): Upload slots requested by the associated Inbox. Each slot contains a name used as its label and destination subfolder name.
* `paths` (array(string)): A list of paths in this bundle.  For performance reasons, this is not provided when listing bundles.
* `bundlepaths` (array(object)): A list of bundlepaths in this bundle.  For performance reasons, this is not provided when listing bundles.
* `password` (string): Password for this bundle.
* `form_field_set_id` (int64): Id of Form Field Set to use with this bundle
* `create_snapshot` (boolean): If true, create a snapshot of this bundle's contents.
* `finalize_snapshot` (boolean): If true, finalize the snapshot of this bundle's contents. Note that `create_snapshot` must also be true.
* `watermark_attachment_file` (file): Preview watermark image applied to all bundle items.
* `watermark_attachment_delete` (boolean): If true, will delete the file stored in watermark_attachment

The functions below use the module's settings. Each is also a method of a client's
`client.bundle` resource, such as
`client.bundle.list(...)`,
which uses that client's configuration instead.


---

## List Share Links

```python
files_sdk.bundle.list({
  "user_id": 1,
  "deleted": False
})
```

### Parameters

* `user_id` (int64): User ID.  Provide a value of `0` to operate the current session's user.
* `cursor` (string): Used for pagination.  When a list request has more records available, cursors are provided in the response headers `X-Files-Cursor-Next` and `X-Files-Cursor-Prev`.  Send one of those cursor value here to resume an existing list from the next available record.  Note: many of our SDKs have iterator methods that will automatically handle cursor-based pagination.
* `per_page` (int64): Number of records to show per page.  (Max: 10000, 1,000 or less is recommended).
* `sort_by` (object): If set, sort records by the specified field in either `asc` or `desc` direction. Valid fields are `expires_at`.
* `filter` (object): If set, return records where the specified field is equal to the supplied value. Valid fields are `created_at`, `expires_at`, `code`, `group_id`, `user_id` or `bypasses_site_expiration_rules`. Valid field combinations are `[ group_id, expires_at ]` and `[ user_id, expires_at ]`.
* `filter_gt` (object): If set, return records where the specified field is greater than the supplied value. Valid fields are `created_at` and `expires_at`.
* `filter_gteq` (object): If set, return records where the specified field is greater than or equal the supplied value. Valid fields are `created_at` and `expires_at`.
* `filter_prefix` (object): If set, return records where the specified field is prefixed by the supplied value. Valid fields are `code`.
* `filter_lt` (object): If set, return records where the specified field is less than the supplied value. Valid fields are `created_at` and `expires_at`.
* `filter_lteq` (object): If set, return records where the specified field is less than or equal the supplied value. Valid fields are `created_at` and `expires_at`.
* `deleted` (boolean): If true, only list deleted Share Links.


---

## Show Share Link

```python
files_sdk.bundle.find(id, {
  "deleted": False
})
```

### Parameters

* `id` (int64): Required - Bundle ID.
* `deleted` (boolean): If true, show a deleted Share Link.


---

## Create Share Link

```python
files_sdk.bundle.create({
  "user_id": 1,
  "paths": ["file.txt"],
  "password": "Password",
  "bypasses_site_expiration_rules": True,
  "form_field_set_id": 1,
  "create_snapshot": False,
  "dont_separate_submissions_by_folder": True,
  "expires_at": "2000-01-01T01:00:00Z",
  "finalize_snapshot": False,
  "max_uses": 1,
  "group_id": 1,
  "internal_name": "Quarterly reports",
  "description": "The public description of the bundle.",
  "note": "The internal note on the bundle.",
  "code": "abc123",
  "path_template": "{{name}}_{{ip}}",
  "path_template_time_zone": "Eastern Time (US & Canada)",
  "permissions": "read",
  "require_registration": False,
  "clickwrap_id": 1,
  "inbox_id": 1,
  "require_share_recipient": False,
  "send_one_time_password_to_recipient_at_registration": True,
  "send_email_receipt_to_uploader": True,
  "skip_email": True,
  "skip_name": True,
  "skip_company": True,
  "start_access_on_date": "2000-01-01T01:00:00Z",
  "snapshot_id": 1,
  "workspace_id": 1,
  "watermark_value": {"gravity": "SouthWest", "max_height_or_width": 20, "transparency": 25}
})
```

### Parameters

* `user_id` (int64): User ID.  Provide a value of `0` to operate the current session's user.
* `paths` (array(string)): Required - A list of paths to include in this bundle.
* `password` (string): Password for this bundle.
* `bypasses_site_expiration_rules` (boolean): If true, this Share Link bypasses site-wide expiration rules. Only site admins may set this.
* `form_field_set_id` (int64): Id of Form Field Set to use with this bundle
* `create_snapshot` (boolean): If true, create a snapshot of this bundle's contents.
* `dont_separate_submissions_by_folder` (boolean): Do not create subfolders for files uploaded to this share. Upload-only Share Links with non-recursive folder access require this to be true. If omitted on create, the API sets it to true for those links. Note: there are subtle security pitfalls with allowing anonymous uploads from multiple users to live in the same folder. We strongly discourage use of this option unless absolutely required.
* `expires_at` (string): Explicit Bundle expiration date/time. If not set, the site-wide expiration setting may apply.
* `finalize_snapshot` (boolean): If true, finalize the snapshot of this bundle's contents. Note that `create_snapshot` must also be true.
* `max_uses` (int64): Visitor limit configured for this Share Link. Null uses the Site-wide cap, if set. The configured limit cannot exceed the Site-wide cap.
* `group_id` (int64): Owning group ID. If set, members of this group can view, edit, and share this Share Link.
* `internal_name` (string): Internal name for identifying this Share Link.
* `description` (string): Public description
* `note` (string): Bundle internal note
* `code` (string): Bundle code.  This code forms the end part of the Public URL.
* `path_template` (string): Template for creating submission subfolders. Can use the uploader's name, email address, ip, company, `strftime` directives, and any custom form data.
* `path_template_time_zone` (string): Timezone to use when rendering timestamps in path templates.
* `permissions` (string): Permissions that apply to Folders in this Share Link.
* `require_registration` (boolean): Show a registration page that captures the downloader's name and email address?
* `clickwrap_id` (int64): ID of the clickwrap to use with this bundle.
* `inbox_id` (int64): ID of the associated inbox, if available.
* `require_share_recipient` (boolean): Only allow access to recipients who have explicitly received the share via an email sent through the Files.com UI?
* `send_one_time_password_to_recipient_at_registration` (boolean): If true, require_share_recipient bundles will send a one-time password to the recipient when they register. Cannot be enabled if the bundle has a password set.
* `send_email_receipt_to_uploader` (boolean): Send delivery receipt to the uploader. Note: For writable share only
* `skip_email` (boolean): BundleRegistrations can be saved without providing email?
* `skip_name` (boolean): BundleRegistrations can be saved without providing name?
* `skip_company` (boolean): BundleRegistrations can be saved without providing company?
* `start_access_on_date` (string): Date when share will start to be accessible. If `nil` access granted right after create.
* `snapshot_id` (int64): ID of the snapshot containing this bundle's contents.
* `workspace_id` (int64): Workspace ID. `0` means the default workspace.
* `watermark_attachment_file` (file): Preview watermark image applied to all bundle items. Pass bytes, a binary stream, a `files_sdk.Attachment` or a JSON file object. See [File Attachments](../README.md#file-attachments).
* `watermark_value` (object): Preview watermark settings applied to all bundle items. Uses the same keys as Behavior.value


---

## Send email(s) with a link to bundle

```python
files_sdk.bundle.share(id, {
  "to": ["johndoe@gmail.com"],
  "note": "Just a note.",
  "recipients": [{"name": "John Doe", "company": "Acme Ltd", "recipient": "johndoe@gmail.com"}]
})
```

### Parameters

* `id` (int64): Required - Bundle ID.
* `to` (array(string)): A list of email addresses to share this bundle with. Required unless `recipients` is used.
* `note` (string): Note to include in email.
* `recipients` (array(object)): A list of recipients to share this bundle with. Required unless `to` is used.


---

## Update Share Link

```python
files_sdk.bundle.update(id, {
  "paths": ["file.txt"],
  "password": "Password",
  "bypasses_site_expiration_rules": True,
  "form_field_set_id": 1,
  "clickwrap_id": 1,
  "code": "abc123",
  "create_snapshot": False,
  "description": "The public description of the bundle.",
  "dont_separate_submissions_by_folder": True,
  "expires_at": "2000-01-01T01:00:00Z",
  "finalize_snapshot": False,
  "inbox_id": 1,
  "max_uses": 1,
  "group_id": 1,
  "internal_name": "Quarterly reports",
  "note": "The internal note on the bundle.",
  "path_template": "{{name}}_{{ip}}",
  "path_template_time_zone": "Eastern Time (US & Canada)",
  "permissions": "read",
  "require_registration": False,
  "require_share_recipient": False,
  "send_one_time_password_to_recipient_at_registration": True,
  "send_email_receipt_to_uploader": True,
  "skip_company": True,
  "start_access_on_date": "2000-01-01T01:00:00Z",
  "skip_email": True,
  "skip_name": True,
  "user_id": 1,
  "watermark_attachment_delete": False,
  "watermark_value": {"gravity": "SouthWest", "max_height_or_width": 20, "transparency": 25},
  "workspace_id": 1
})
```

### Parameters

* `id` (int64): Required - Bundle ID.
* `paths` (array(string)): A list of paths to include in this bundle.
* `password` (string): Password for this bundle.
* `bypasses_site_expiration_rules` (boolean): If true, this Share Link bypasses site-wide expiration rules. Only site admins may set this.
* `form_field_set_id` (int64): Id of Form Field Set to use with this bundle
* `clickwrap_id` (int64): ID of the clickwrap to use with this bundle.
* `code` (string): Bundle code.  This code forms the end part of the Public URL.
* `create_snapshot` (boolean): If true, create a snapshot of this bundle's contents.
* `description` (string): Public description
* `dont_separate_submissions_by_folder` (boolean): Do not create subfolders for files uploaded to this share. Upload-only Share Links with non-recursive folder access require this to be true. If omitted on create, the API sets it to true for those links. Note: there are subtle security pitfalls with allowing anonymous uploads from multiple users to live in the same folder. We strongly discourage use of this option unless absolutely required.
* `expires_at` (string): Explicit Bundle expiration date/time. If not set, the site-wide expiration setting may apply.
* `finalize_snapshot` (boolean): If true, finalize the snapshot of this bundle's contents. Note that `create_snapshot` must also be true.
* `inbox_id` (int64): ID of the associated inbox, if available.
* `max_uses` (int64): Visitor limit configured for this Share Link. Null uses the Site-wide cap, if set. The configured limit cannot exceed the Site-wide cap.
* `group_id` (int64): Owning group ID. If set, members of this group can view, edit, and share this Share Link.
* `internal_name` (string): Internal name for identifying this Share Link.
* `note` (string): Bundle internal note
* `path_template` (string): Template for creating submission subfolders. Can use the uploader's name, email address, ip, company, `strftime` directives, and any custom form data.
* `path_template_time_zone` (string): Timezone to use when rendering timestamps in path templates.
* `permissions` (string): Permissions that apply to Folders in this Share Link.
* `require_registration` (boolean): Show a registration page that captures the downloader's name and email address?
* `require_share_recipient` (boolean): Only allow access to recipients who have explicitly received the share via an email sent through the Files.com UI?
* `send_one_time_password_to_recipient_at_registration` (boolean): If true, require_share_recipient bundles will send a one-time password to the recipient when they register. Cannot be enabled if the bundle has a password set.
* `send_email_receipt_to_uploader` (boolean): Send delivery receipt to the uploader. Note: For writable share only
* `skip_company` (boolean): BundleRegistrations can be saved without providing company?
* `start_access_on_date` (string): Date when share will start to be accessible. If `nil` access granted right after create.
* `skip_email` (boolean): BundleRegistrations can be saved without providing email?
* `skip_name` (boolean): BundleRegistrations can be saved without providing name?
* `user_id` (int64): The owning user id. Only site admins can set this.
* `watermark_attachment_delete` (boolean): If true, will delete the file stored in watermark_attachment
* `watermark_attachment_file` (file): Preview watermark image applied to all bundle items. Pass bytes, a binary stream, a `files_sdk.Attachment` or a JSON file object. See [File Attachments](../README.md#file-attachments).
* `watermark_value` (object): Preview watermark settings applied to all bundle items. Uses the same keys as Behavior.value
* `workspace_id` (int64): Workspace ID. `0` means the default workspace.


---

## Update Bundle Path

```python
files_sdk.bundle.update_bundle(id, path, {
  "recursive": True
})
```

### Parameters

* `id` (int64): Required - Bundle ID.
* `path` (string): Required - Path to operate on.
* `recursive` (boolean): Required - Allow access to subfolders content?


---

## Delete Share Link

```python
files_sdk.bundle.delete(id)
```

### Parameters

* `id` (int64): Required - Bundle ID.


---

## Send email(s) with a link to bundle

```python
bundle = files_sdk.bundle.find(id)
bundle.share({
  "to": ["johndoe@gmail.com"],
  "note": "Just a note.",
  "recipients": [{"name": "John Doe", "company": "Acme Ltd", "recipient": "johndoe@gmail.com"}]
})
```

### Parameters

* `id` (int64): Required - Bundle ID.
* `to` (array(string)): A list of email addresses to share this bundle with. Required unless `recipients` is used.
* `note` (string): Note to include in email.
* `recipients` (array(object)): A list of recipients to share this bundle with. Required unless `to` is used.


---

## Update Share Link

```python
bundle = files_sdk.bundle.find(id)
bundle.update({
  "paths": ["file.txt"],
  "password": "Password",
  "bypasses_site_expiration_rules": True,
  "form_field_set_id": 1,
  "clickwrap_id": 1,
  "code": "abc123",
  "create_snapshot": False,
  "description": "The public description of the bundle.",
  "dont_separate_submissions_by_folder": True,
  "expires_at": "2000-01-01T01:00:00Z",
  "finalize_snapshot": False,
  "inbox_id": 1,
  "max_uses": 1,
  "group_id": 1,
  "internal_name": "Quarterly reports",
  "note": "The internal note on the bundle.",
  "path_template": "{{name}}_{{ip}}",
  "path_template_time_zone": "Eastern Time (US & Canada)",
  "permissions": "read",
  "require_registration": False,
  "require_share_recipient": False,
  "send_one_time_password_to_recipient_at_registration": True,
  "send_email_receipt_to_uploader": True,
  "skip_company": True,
  "start_access_on_date": "2000-01-01T01:00:00Z",
  "skip_email": True,
  "skip_name": True,
  "user_id": 1,
  "watermark_attachment_delete": False,
  "watermark_value": {"gravity": "SouthWest", "max_height_or_width": 20, "transparency": 25},
  "workspace_id": 1
})
```

### Parameters

* `id` (int64): Required - Bundle ID.
* `paths` (array(string)): A list of paths to include in this bundle.
* `password` (string): Password for this bundle.
* `bypasses_site_expiration_rules` (boolean): If true, this Share Link bypasses site-wide expiration rules. Only site admins may set this.
* `form_field_set_id` (int64): Id of Form Field Set to use with this bundle
* `clickwrap_id` (int64): ID of the clickwrap to use with this bundle.
* `code` (string): Bundle code.  This code forms the end part of the Public URL.
* `create_snapshot` (boolean): If true, create a snapshot of this bundle's contents.
* `description` (string): Public description
* `dont_separate_submissions_by_folder` (boolean): Do not create subfolders for files uploaded to this share. Upload-only Share Links with non-recursive folder access require this to be true. If omitted on create, the API sets it to true for those links. Note: there are subtle security pitfalls with allowing anonymous uploads from multiple users to live in the same folder. We strongly discourage use of this option unless absolutely required.
* `expires_at` (string): Explicit Bundle expiration date/time. If not set, the site-wide expiration setting may apply.
* `finalize_snapshot` (boolean): If true, finalize the snapshot of this bundle's contents. Note that `create_snapshot` must also be true.
* `inbox_id` (int64): ID of the associated inbox, if available.
* `max_uses` (int64): Visitor limit configured for this Share Link. Null uses the Site-wide cap, if set. The configured limit cannot exceed the Site-wide cap.
* `group_id` (int64): Owning group ID. If set, members of this group can view, edit, and share this Share Link.
* `internal_name` (string): Internal name for identifying this Share Link.
* `note` (string): Bundle internal note
* `path_template` (string): Template for creating submission subfolders. Can use the uploader's name, email address, ip, company, `strftime` directives, and any custom form data.
* `path_template_time_zone` (string): Timezone to use when rendering timestamps in path templates.
* `permissions` (string): Permissions that apply to Folders in this Share Link.
* `require_registration` (boolean): Show a registration page that captures the downloader's name and email address?
* `require_share_recipient` (boolean): Only allow access to recipients who have explicitly received the share via an email sent through the Files.com UI?
* `send_one_time_password_to_recipient_at_registration` (boolean): If true, require_share_recipient bundles will send a one-time password to the recipient when they register. Cannot be enabled if the bundle has a password set.
* `send_email_receipt_to_uploader` (boolean): Send delivery receipt to the uploader. Note: For writable share only
* `skip_company` (boolean): BundleRegistrations can be saved without providing company?
* `start_access_on_date` (string): Date when share will start to be accessible. If `nil` access granted right after create.
* `skip_email` (boolean): BundleRegistrations can be saved without providing email?
* `skip_name` (boolean): BundleRegistrations can be saved without providing name?
* `user_id` (int64): The owning user id. Only site admins can set this.
* `watermark_attachment_delete` (boolean): If true, will delete the file stored in watermark_attachment
* `watermark_attachment_file` (file): Preview watermark image applied to all bundle items. Pass bytes, a binary stream, a `files_sdk.Attachment` or a JSON file object. See [File Attachments](../README.md#file-attachments).
* `watermark_value` (object): Preview watermark settings applied to all bundle items. Uses the same keys as Behavior.value
* `workspace_id` (int64): Workspace ID. `0` means the default workspace.


---

## Update Bundle Path

```python
bundle = files_sdk.bundle.find(id)
bundle.update_bundle({
  "path": "path",
  "recursive": True
})
```

### Parameters

* `id` (int64): Required - Bundle ID.
* `path` (string): Required - Path to operate on.
* `recursive` (boolean): Required - Allow access to subfolders content?


---

## Delete Share Link

```python
bundle = files_sdk.bundle.find(id)
bundle.delete()
```

### Parameters

* `id` (int64): Required - Bundle ID.
