# CustomDomain

## Example CustomDomain Object

The API sends each `CustomDomain` record as JSON, such as:

```json
{
  "id": 1,
  "workspace_id": 1,
  "available_to_all_workspaces": false,
  "outbound_ip_addresses": [
    "203.0.113.1",
    "203.0.113.2"
  ],
  "domain": "files.example.com",
  "destination": "site_alias",
  "s3_cors_allowed_origins": [
    "https://portal.example.com"
  ],
  "dns_status": "correct",
  "ssl_certificate_id": 1,
  "brick_managed": true,
  "folder_behavior_id": 1,
  "ip_addresses": [
    "203.0.113.1",
    "203.0.113.2"
  ],
  "created_at": "2000-01-01T01:00:00Z",
  "updated_at": "2000-01-01T01:00:00Z"
}
```

* `id` (int64): Custom Domain ID.
* `workspace_id` (int64): Workspace ID (0 for the default workspace).
* `available_to_all_workspaces` (boolean): Allow all workspaces to use this default-workspace Custom Domain.
* `outbound_ip_addresses` (array(string)): Eligible public IP addresses for Remote Server outbound connections. Empty when this Custom Domain is not eligible for outbound selection.
* `domain` (string): Customer-owned domain name.
* `destination` (string): Where this custom domain routes. Can be `site_alias`, `public_hosting`, `s3_endpoint`, `file_content`, or `unassigned` (not routing traffic). Each Site can have one File Content domain in its default workspace. It applies to the whole Site and uses the Site's existing dedicated HTTPS IPs. Set to `unassigned` automatically when a bound `public_hosting` folder behavior is deleted, and can be set manually via the API for any reason.
* `s3_cors_allowed_origins` (array(string)): Exact HTTP or HTTPS origins allowed to make cross-origin S3 requests on this custom domain. Requires destination s3_endpoint. Include nondefault ports when needed. Wildcards and null origins are not supported. An unset or empty list disables CORS.
* `dns_status` (string): Current DNS verification status.
* `ssl_certificate_id` (int64): Current SSL certificate ID.
* `brick_managed` (boolean): Is this domain's SSL certificate automatically managed and renewed by Files.com?
* `folder_behavior_id` (int64): Public Hosting behavior ID when this domain routes to a specific Public Hosting behavior.  Preserved as historical context when `destination` becomes `unassigned`.
* `ip_addresses` (array(string)): Dedicated public IP addresses allocated to this Custom Domain.
* `created_at` (date-time): When this Custom Domain was created.
* `updated_at` (date-time): When this Custom Domain was last updated.

The functions below use the module's settings. Each is also a method of a client's
`client.custom_domain` resource, such as
`client.custom_domain.list(...)`,
which uses that client's configuration instead.


---

## List Custom Domains

```python
files_sdk.custom_domain.list()
```

### Parameters

* `cursor` (string): Used for pagination.  When a list request has more records available, cursors are provided in the response headers `X-Files-Cursor-Next` and `X-Files-Cursor-Prev`.  Send one of those cursor value here to resume an existing list from the next available record.  Note: many of our SDKs have iterator methods that will automatically handle cursor-based pagination.
* `per_page` (int64): Number of records to show per page.  (Max: 10000, 1,000 or less is recommended).
* `sort_by` (object): If set, sort records by the specified field in either `asc` or `desc` direction. Valid fields are `workspace_id`, `id` or `available_to_all_workspaces`.
* `filter` (object): If set, return records where the specified field is equal to the supplied value. Valid fields are `workspace_id`.


---

## Show Custom Domain

```python
files_sdk.custom_domain.find(id)
```

### Parameters

* `id` (int64): Required - Custom Domain ID.


---

## Create Custom Domain

```python
files_sdk.custom_domain.create({
  "available_to_all_workspaces": False,
  "workspace_id": 0,
  "destination": "site_alias",
  "s3_cors_allowed_origins": ["https://portal.example.com"],
  "folder_behavior_id": 1,
  "ssl_certificate_id": 1,
  "domain": "files.example.com"
})
```

### Parameters

* `available_to_all_workspaces` (boolean): Allow all workspaces to use this default-workspace Custom Domain.
* `workspace_id` (int64): Workspace ID (0 for the default workspace).
* `destination` (string): Where this custom domain routes. Can be `site_alias`, `public_hosting`, `s3_endpoint`, `file_content`, or `unassigned` (not routing traffic). Each Site can have one File Content domain in its default workspace. It applies to the whole Site and uses the Site's existing dedicated HTTPS IPs. Set to `unassigned` automatically when a bound `public_hosting` folder behavior is deleted, and can be set manually via the API for any reason.
* `s3_cors_allowed_origins` (array(string)): Exact HTTP or HTTPS origins allowed to make cross-origin S3 requests on this custom domain. Requires destination s3_endpoint. Include nondefault ports when needed. Wildcards and null origins are not supported. An unset or empty list disables CORS.
* `folder_behavior_id` (int64): Public Hosting behavior ID when this domain routes to a specific Public Hosting behavior.  Preserved as historical context when `destination` becomes `unassigned`.
* `ssl_certificate_id` (int64): Current SSL certificate ID.
* `domain` (string): Required - Customer-owned domain name.


---

## Allocate dedicated IP addresses to this Custom Domain

```python
files_sdk.custom_domain.create_allocate_ip(id, {
  "count": 1
})
```

### Parameters

* `id` (int64): Required - Custom Domain ID.
* `count` (int64): Required - Number of dedicated IP addresses to allocate.


---

## Update Custom Domain

```python
files_sdk.custom_domain.update(id, {
  "available_to_all_workspaces": False,
  "workspace_id": 0,
  "destination": "site_alias",
  "s3_cors_allowed_origins": ["https://portal.example.com"],
  "folder_behavior_id": 1,
  "ssl_certificate_id": 1,
  "domain": "files.example.com"
})
```

### Parameters

* `id` (int64): Required - Custom Domain ID.
* `available_to_all_workspaces` (boolean): Allow all workspaces to use this default-workspace Custom Domain.
* `workspace_id` (int64): Workspace ID (0 for the default workspace).
* `destination` (string): Where this custom domain routes. Can be `site_alias`, `public_hosting`, `s3_endpoint`, `file_content`, or `unassigned` (not routing traffic). Each Site can have one File Content domain in its default workspace. It applies to the whole Site and uses the Site's existing dedicated HTTPS IPs. Set to `unassigned` automatically when a bound `public_hosting` folder behavior is deleted, and can be set manually via the API for any reason.
* `s3_cors_allowed_origins` (array(string)): Exact HTTP or HTTPS origins allowed to make cross-origin S3 requests on this custom domain. Requires destination s3_endpoint. Include nondefault ports when needed. Wildcards and null origins are not supported. An unset or empty list disables CORS.
* `folder_behavior_id` (int64): Public Hosting behavior ID when this domain routes to a specific Public Hosting behavior.  Preserved as historical context when `destination` becomes `unassigned`.
* `ssl_certificate_id` (int64): Current SSL certificate ID.
* `domain` (string): Customer-owned domain name.


---

## Delete Custom Domain

```python
files_sdk.custom_domain.delete(id)
```

### Parameters

* `id` (int64): Required - Custom Domain ID.


---

## Update Custom Domain

```python
custom_domain = files_sdk.custom_domain.find(id)
custom_domain.update({
  "available_to_all_workspaces": False,
  "workspace_id": 0,
  "destination": "site_alias",
  "s3_cors_allowed_origins": ["https://portal.example.com"],
  "folder_behavior_id": 1,
  "ssl_certificate_id": 1,
  "domain": "files.example.com"
})
```

### Parameters

* `id` (int64): Required - Custom Domain ID.
* `available_to_all_workspaces` (boolean): Allow all workspaces to use this default-workspace Custom Domain.
* `workspace_id` (int64): Workspace ID (0 for the default workspace).
* `destination` (string): Where this custom domain routes. Can be `site_alias`, `public_hosting`, `s3_endpoint`, `file_content`, or `unassigned` (not routing traffic). Each Site can have one File Content domain in its default workspace. It applies to the whole Site and uses the Site's existing dedicated HTTPS IPs. Set to `unassigned` automatically when a bound `public_hosting` folder behavior is deleted, and can be set manually via the API for any reason.
* `s3_cors_allowed_origins` (array(string)): Exact HTTP or HTTPS origins allowed to make cross-origin S3 requests on this custom domain. Requires destination s3_endpoint. Include nondefault ports when needed. Wildcards and null origins are not supported. An unset or empty list disables CORS.
* `folder_behavior_id` (int64): Public Hosting behavior ID when this domain routes to a specific Public Hosting behavior.  Preserved as historical context when `destination` becomes `unassigned`.
* `ssl_certificate_id` (int64): Current SSL certificate ID.
* `domain` (string): Customer-owned domain name.


---

## Delete Custom Domain

```python
custom_domain = files_sdk.custom_domain.find(id)
custom_domain.delete()
```

### Parameters

* `id` (int64): Required - Custom Domain ID.
