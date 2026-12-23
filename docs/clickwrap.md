# Clickwrap

## Example Clickwrap Object

The API sends each `Clickwrap` record as JSON, such as:

```json
{
  "id": 1,
  "name": "Example Site NDA for Files.com Use",
  "body": "[Legal body text]",
  "use_with_users": "example",
  "use_with_bundles": "example",
  "use_with_inboxes": "example",
  "in_use": true
}
```

* `id` (int64): Clickwrap ID
* `name` (string): Name of the Clickwrap agreement (used when selecting from multiple Clickwrap agreements.)
* `body` (string): Body text of Clickwrap (supports Markdown formatting). Cannot be changed while the Clickwrap is in use. Create a new Clickwrap for revised terms.
* `use_with_users` (string): Use this Clickwrap for Users?  Values: `none`, `require` (new user signup via email invitation only), `require_all_users_once` (show to all users at their next web login; once accepted, not shown again), `require_all_users_always` (show to all users on every web login).
* `use_with_bundles` (string): Use this Clickwrap for Bundles?
* `use_with_inboxes` (string): Use this Clickwrap for Inboxes?
* `in_use` (boolean): Is this Clickwrap in use by users, Share Links, or Inboxes, or retained for recorded user acceptances?

The functions below use the module's settings. Each is also a method of a client's
`client.clickwrap` resource, such as
`client.clickwrap.list(...)`,
which uses that client's configuration instead.


---

## List Clickwraps

```python
files_sdk.clickwrap.list()
```

### Parameters

* `cursor` (string): Used for pagination.  When a list request has more records available, cursors are provided in the response headers `X-Files-Cursor-Next` and `X-Files-Cursor-Prev`.  Send one of those cursor value here to resume an existing list from the next available record.  Note: many of our SDKs have iterator methods that will automatically handle cursor-based pagination.
* `per_page` (int64): Number of records to show per page.  (Max: 10000, 1,000 or less is recommended).
* `sort_by` (object): If set, sort records by the specified field in either `asc` or `desc` direction. Valid fields are .


---

## Show Clickwrap

```python
files_sdk.clickwrap.find(id)
```

### Parameters

* `id` (int64): Required - Clickwrap ID.


---

## Create Clickwrap

```python
files_sdk.clickwrap.create({
  "name": "Example Site NDA for Files.com Use",
  "body": "[Legal body text]",
  "use_with_bundles": "example",
  "use_with_inboxes": "example",
  "use_with_users": "example"
})
```

### Parameters

* `name` (string): Name of the Clickwrap agreement (used when selecting from multiple Clickwrap agreements.)
* `body` (string): Body text of Clickwrap (supports Markdown formatting). Cannot be changed while the Clickwrap is in use. Create a new Clickwrap for revised terms.
* `use_with_bundles` (string): Use this Clickwrap for Bundles?
* `use_with_inboxes` (string): Use this Clickwrap for Inboxes?
* `use_with_users` (string): Use this Clickwrap for Users?  Values: `none`, `require` (new user signup via email invitation only), `require_all_users_once` (show to all users at their next web login; once accepted, not shown again), `require_all_users_always` (show to all users on every web login).


---

## Update Clickwrap

```python
files_sdk.clickwrap.update(id, {
  "name": "Example Site NDA for Files.com Use",
  "body": "[Legal body text]",
  "use_with_bundles": "example",
  "use_with_inboxes": "example",
  "use_with_users": "example"
})
```

### Parameters

* `id` (int64): Required - Clickwrap ID.
* `name` (string): Name of the Clickwrap agreement (used when selecting from multiple Clickwrap agreements.)
* `body` (string): Body text of Clickwrap (supports Markdown formatting). Cannot be changed while the Clickwrap is in use. Create a new Clickwrap for revised terms.
* `use_with_bundles` (string): Use this Clickwrap for Bundles?
* `use_with_inboxes` (string): Use this Clickwrap for Inboxes?
* `use_with_users` (string): Use this Clickwrap for Users?  Values: `none`, `require` (new user signup via email invitation only), `require_all_users_once` (show to all users at their next web login; once accepted, not shown again), `require_all_users_always` (show to all users on every web login).


---

## Delete Clickwrap

```python
files_sdk.clickwrap.delete(id)
```

### Parameters

* `id` (int64): Required - Clickwrap ID.


---

## Update Clickwrap

```python
clickwrap = files_sdk.clickwrap.find(id)
clickwrap.update({
  "name": "Example Site NDA for Files.com Use",
  "body": "[Legal body text]",
  "use_with_bundles": "example",
  "use_with_inboxes": "example",
  "use_with_users": "example"
})
```

### Parameters

* `id` (int64): Required - Clickwrap ID.
* `name` (string): Name of the Clickwrap agreement (used when selecting from multiple Clickwrap agreements.)
* `body` (string): Body text of Clickwrap (supports Markdown formatting). Cannot be changed while the Clickwrap is in use. Create a new Clickwrap for revised terms.
* `use_with_bundles` (string): Use this Clickwrap for Bundles?
* `use_with_inboxes` (string): Use this Clickwrap for Inboxes?
* `use_with_users` (string): Use this Clickwrap for Users?  Values: `none`, `require` (new user signup via email invitation only), `require_all_users_once` (show to all users at their next web login; once accepted, not shown again), `require_all_users_always` (show to all users on every web login).


---

## Delete Clickwrap

```python
clickwrap = files_sdk.clickwrap.find(id)
clickwrap.delete()
```

### Parameters

* `id` (int64): Required - Clickwrap ID.
