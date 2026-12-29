# InboxUpload

## Example InboxUpload Object

The API sends each `InboxUpload` record as JSON, such as:

```json
{
  "inbox_registration": {
    "code": "abc123",
    "name": "account",
    "company": "Action Verb",
    "email": "john.doe@files.com",
    "ip": "10.1.1.1",
    "clickwrap_body": "example",
    "form_field_set_id": 1,
    "form_field_data": {
      "key": "example value"
    },
    "inbox_id": 1,
    "inbox_recipient_id": 1,
    "inbox_title": "example",
    "created_at": "2000-01-01T01:00:00Z"
  },
  "path": "a/b/test.txt",
  "created_at": "2000-01-01T01:00:00Z"
}
```

* `inbox_registration` (InboxRegistration): 
* `path` (string): Upload path. This must be slash-delimited, but it must neither start nor end with a slash. Maximum of 5000 characters.
* `created_at` (date-time): Upload date/time

The functions below use the module's settings. Each is also a method of a client's
`client.inbox_upload` resource, such as
`client.inbox_upload.list(...)`,
which uses that client's configuration instead.


---

## List Inbox Uploads

```python
files_sdk.inbox_upload.list({
  "inbox_id": 1,
  "inbox_registration_id": 1
})
```

### Parameters

* `cursor` (string): Used for pagination.  When a list request has more records available, cursors are provided in the response headers `X-Files-Cursor-Next` and `X-Files-Cursor-Prev`.  Send one of those cursor value here to resume an existing list from the next available record.  Note: many of our SDKs have iterator methods that will automatically handle cursor-based pagination.
* `per_page` (int64): Number of records to show per page.  (Max: 10000, 1,000 or less is recommended).
* `sort_by` (object): If set, sort records by the specified field in either `asc` or `desc` direction. Valid fields are `created_at`.
* `filter` (object): If set, return records where the specified field is equal to the supplied value. Valid fields are `created_at`, `folder_behavior_id` or `inbox_registration_id`. Valid field combinations are `[ folder_behavior_id, created_at ]`, `[ inbox_registration_id, created_at ]`, `[ folder_behavior_id, inbox_registration_id ]` or `[ folder_behavior_id, inbox_registration_id, created_at ]`.
* `filter_gt` (object): If set, return records where the specified field is greater than the supplied value. Valid fields are `created_at`.
* `filter_gteq` (object): If set, return records where the specified field is greater than or equal the supplied value. Valid fields are `created_at`.
* `filter_lt` (object): If set, return records where the specified field is less than the supplied value. Valid fields are `created_at`.
* `filter_lteq` (object): If set, return records where the specified field is less than or equal the supplied value. Valid fields are `created_at`.
* `inbox_id` (int64): ID of the associated Inbox. Either this or `inbox_registration_id` is required if the user is not a Site Admin.
* `inbox_registration_id` (int64): ID of the associated Inbox Registration. Either this or `inbox_id` is required if the user is not a Site Admin.
