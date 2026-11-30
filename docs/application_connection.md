# ApplicationConnection

## Example ApplicationConnection Object

The API sends each `ApplicationConnection` record as JSON, such as:

```json
{
  "id": 1,
  "workspace_id": 1,
  "name": "example",
  "application_key": "example",
  "origin": "example",
  "secret_id": 1,
  "authentication": "example",
  "created_at": "2000-01-01T01:00:00Z",
  "updated_at": "2000-01-01T01:00:00Z"
}
```

* `id` (int64): Connection ID.
* `workspace_id` (int64): Workspace that owns this connection.
* `name` (string): Connection display name.
* `application_key` (string): Application key from the Automation applications list.
* `origin` (string): HTTPS origin for this connection.
* `secret_id` (int64): ID of the credential in the Secret Store, if the connection uses a credential.
* `authentication` (object): Current credential type and placement, without the secret value.
* `created_at` (date-time): Time the connection was created.
* `updated_at` (date-time): Time the connection was updated.

The functions below use the module's settings. Each is also a method of a client's
`client.application_connection` resource, such as
`client.application_connection.list(...)`,
which uses that client's configuration instead.


---

## List Application Connections

```python
files_sdk.application_connection.list()
```

### Parameters

* `cursor` (string): Used for pagination.  When a list request has more records available, cursors are provided in the response headers `X-Files-Cursor-Next` and `X-Files-Cursor-Prev`.  Send one of those cursor value here to resume an existing list from the next available record.  Note: many of our SDKs have iterator methods that will automatically handle cursor-based pagination.
* `per_page` (int64): Number of records to show per page.  (Max: 10000, 1,000 or less is recommended).
* `sort_by` (object): If set, sort records by the specified field in either `asc` or `desc` direction. Valid fields are `workspace_id`, `name` or `application_key`.
* `filter` (object): If set, return records where the specified field is equal to the supplied value. Valid fields are `workspace_id` and `application_key`. Valid field combinations are `[ workspace_id, application_key ]`.
* `filter_prefix` (object): If set, return records where the specified field is prefixed by the supplied value. Valid fields are `application_key`.


---

## Show Application Connection

```python
files_sdk.application_connection.find(id)
```

### Parameters

* `id` (int64): Required - Application Connection ID.


---

## Create Application Connection

```python
files_sdk.application_connection.create({
  "name": "example",
  "secret_id": 1,
  "application_key": "example",
  "origin": "example",
  "workspace_id": 1
})
```

### Parameters

* `name` (string): Required - Connection display name.
* `secret_id` (int64): ID of the credential in the Secret Store, if the connection uses a credential.
* `application_key` (string): Required - Application key from the Automation applications list.
* `origin` (string): Required - HTTPS origin for this connection.
* `workspace_id` (int64): Workspace that owns this connection.


---

## Update Application Connection

```python
files_sdk.application_connection.update(id, {
  "name": "example",
  "secret_id": 1
})
```

### Parameters

* `id` (int64): Required - Application Connection ID.
* `name` (string): Connection display name.
* `secret_id` (int64): ID of the credential in the Secret Store, if the connection uses a credential.


---

## Delete Application Connection

```python
files_sdk.application_connection.delete(id)
```

### Parameters

* `id` (int64): Required - Application Connection ID.


---

## Update Application Connection

```python
application_connection = files_sdk.application_connection.find(id)
application_connection.update({
  "name": "example",
  "secret_id": 1
})
```

### Parameters

* `id` (int64): Required - Application Connection ID.
* `name` (string): Connection display name.
* `secret_id` (int64): ID of the credential in the Secret Store, if the connection uses a credential.


---

## Delete Application Connection

```python
application_connection = files_sdk.application_connection.find(id)
application_connection.delete()
```

### Parameters

* `id` (int64): Required - Application Connection ID.
