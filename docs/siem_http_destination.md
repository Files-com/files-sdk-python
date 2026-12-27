# SiemHttpDestination

## Example SiemHttpDestination Object

The API sends each `SiemHttpDestination` record as JSON, such as:

```json
{
  "id": 1,
  "name": "example",
  "destination_type": "example",
  "destination_url": "example",
  "file_destination_path": "example",
  "file_format": "example",
  "file_interval_minutes": 1,
  "additional_headers": {
    "Authorization": "Bearer YOUR_TOKEN"
  },
  "sending_active": true,
  "generic_payload_type": "example",
  "splunk_token_masked": "example",
  "crowdstrike_token_masked": "example",
  "azure_dcr_immutable_id": "example",
  "azure_stream_name": "example",
  "azure_oauth_client_credentials_tenant_id": "example",
  "azure_oauth_client_credentials_client_id": "example",
  "azure_oauth_client_credentials_client_secret_masked": "example",
  "qradar_username": "example",
  "qradar_password_masked": "example",
  "solar_winds_token_masked": "example",
  "new_relic_api_key_masked": "example",
  "datadog_api_key_masked": "example",
  "action_send_enabled": true,
  "action_entries_sent": 1,
  "sftp_action_send_enabled": true,
  "sftp_action_entries_sent": 1,
  "ftp_action_send_enabled": true,
  "ftp_action_entries_sent": 1,
  "web_dav_action_send_enabled": true,
  "web_dav_action_entries_sent": 1,
  "sync_send_enabled": true,
  "sync_entries_sent": 1,
  "outbound_connection_send_enabled": true,
  "outbound_connection_entries_sent": 1,
  "automation_send_enabled": true,
  "automation_entries_sent": 1,
  "api_request_send_enabled": true,
  "api_request_entries_sent": 1,
  "public_hosting_request_send_enabled": true,
  "public_hosting_request_entries_sent": 1,
  "email_send_enabled": true,
  "email_entries_sent": 1,
  "exavault_api_request_send_enabled": true,
  "exavault_api_request_entries_sent": 1,
  "settings_change_send_enabled": true,
  "settings_change_entries_sent": 1,
  "last_http_call_target_type": "destination_url",
  "last_http_call_success": true,
  "last_http_call_response_code": 1,
  "last_http_call_response_body": "example",
  "last_http_call_error_message": "example",
  "last_http_call_time": "example",
  "last_http_call_duration_ms": 1,
  "most_recent_http_call_success_time": "example",
  "connection_test_entry": "example"
}
```

* `id` (int64): SIEM HTTP Destination ID
* `name` (string): Name for this Destination
* `destination_type` (string): Destination Type
* `destination_url` (string): Destination Url. Changing this clears any saved tokens, keys, and passwords that are not provided with the change.
* `file_destination_path` (string): Applicable only for destination type: file. Destination folder path on Files.com.
* `file_format` (string): Applicable only for destination type: file. Generated file format.
* `file_interval_minutes` (int64): Applicable only for destination type: file. Interval, in minutes, between file deliveries.
* `additional_headers` (object): Additional HTTP Headers included in calls to the destination URL
* `sending_active` (boolean): Whether this SIEM HTTP Destination is currently being sent to or not
* `generic_payload_type` (string): Applicable only for destination type: generic. Indicates the type of HTTP body. Can be json_newline or json_array. json_newline is multiple log entries as JSON separated by newlines. json_array is a single JSON array containing multiple log entries as JSON.
* `splunk_token_masked` (string): Applicable only for destination types: splunk, splunk_compatible. Authentication token for the destination.
* `crowdstrike_token_masked` (string): Applicable only for destination type: crowdstrike. Authentication token provided by Crowdstrike.
* `azure_dcr_immutable_id` (string): Applicable only for destination types: azure, azure_legacy. Immutable ID of the Data Collection Rule.
* `azure_stream_name` (string): Applicable only for destination type: azure. Name of the stream in the DCR that represents the destination table.
* `azure_oauth_client_credentials_tenant_id` (string): Applicable only for destination types: azure, azure_legacy. Client Credentials OAuth Tenant ID.
* `azure_oauth_client_credentials_client_id` (string): Applicable only for destination types: azure, azure_legacy. Client Credentials OAuth Client ID.
* `azure_oauth_client_credentials_client_secret_masked` (string): Applicable only for destination types: azure, azure_legacy. Client Credentials OAuth Client Secret.
* `qradar_username` (string): Applicable only for destination type: qradar. Basic auth username provided by QRadar.
* `qradar_password_masked` (string): Applicable only for destination type: qradar. Basic auth password provided by QRadar.
* `solar_winds_token_masked` (string): Applicable only for destination type: solar_winds. Authentication token provided by Solar Winds.
* `new_relic_api_key_masked` (string): Applicable only for destination type: new_relic. API key provided by New Relic.
* `datadog_api_key_masked` (string): Applicable only for destination type: datadog. API key provided by Datadog.
* `action_send_enabled` (boolean): Whether or not sending is enabled for action logs.
* `action_entries_sent` (int64): Number of log entries sent for the lifetime of this destination.
* `sftp_action_send_enabled` (boolean): Whether or not sending is enabled for sftp_action logs.
* `sftp_action_entries_sent` (int64): Number of log entries sent for the lifetime of this destination.
* `ftp_action_send_enabled` (boolean): Whether or not sending is enabled for ftp_action logs.
* `ftp_action_entries_sent` (int64): Number of log entries sent for the lifetime of this destination.
* `web_dav_action_send_enabled` (boolean): Whether or not sending is enabled for web_dav_action logs.
* `web_dav_action_entries_sent` (int64): Number of log entries sent for the lifetime of this destination.
* `sync_send_enabled` (boolean): Whether or not sending is enabled for sync logs.
* `sync_entries_sent` (int64): Number of log entries sent for the lifetime of this destination.
* `outbound_connection_send_enabled` (boolean): Whether or not sending is enabled for outbound_connection logs.
* `outbound_connection_entries_sent` (int64): Number of log entries sent for the lifetime of this destination.
* `automation_send_enabled` (boolean): Whether or not sending is enabled for automation logs.
* `automation_entries_sent` (int64): Number of log entries sent for the lifetime of this destination.
* `api_request_send_enabled` (boolean): Whether or not sending is enabled for api_request logs.
* `api_request_entries_sent` (int64): Number of log entries sent for the lifetime of this destination.
* `public_hosting_request_send_enabled` (boolean): Whether or not sending is enabled for public_hosting_request logs.
* `public_hosting_request_entries_sent` (int64): Number of log entries sent for the lifetime of this destination.
* `email_send_enabled` (boolean): Whether or not sending is enabled for email logs.
* `email_entries_sent` (int64): Number of log entries sent for the lifetime of this destination.
* `exavault_api_request_send_enabled` (boolean): Whether or not sending is enabled for exavault_api_request logs.
* `exavault_api_request_entries_sent` (int64): Number of log entries sent for the lifetime of this destination.
* `settings_change_send_enabled` (boolean): Whether or not sending is enabled for settings_change logs.
* `settings_change_entries_sent` (int64): Number of log entries sent for the lifetime of this destination.
* `last_http_call_target_type` (string): Type of URL that was last called. Can be `destination_url` or `azure_oauth_client_credentials_url`
* `last_http_call_success` (boolean): Was the last HTTP call made successful?
* `last_http_call_response_code` (int64): Last HTTP Call Response Code
* `last_http_call_response_body` (string): Last HTTP Call Response Body. Large responses are truncated.
* `last_http_call_error_message` (string): Last HTTP Call Error Message if applicable
* `last_http_call_time` (string): Time of Last HTTP Call
* `last_http_call_duration_ms` (int64): Duration of the last HTTP Call in milliseconds
* `most_recent_http_call_success_time` (string): Time of Most Recent Successful HTTP Call
* `connection_test_entry` (string): Connection Test Entry
* `splunk_token` (string): Applicable only for destination types: splunk, splunk_compatible. Authentication token for the destination.
* `crowdstrike_token` (string): Applicable only for destination type: crowdstrike. Authentication token provided by Crowdstrike.
* `azure_oauth_client_credentials_client_secret` (string): Applicable only for destination type: azure. Client Credentials OAuth Client Secret.
* `qradar_password` (string): Applicable only for destination type: qradar. Basic auth password provided by QRadar.
* `solar_winds_token` (string): Applicable only for destination type: solar_winds. Authentication token provided by Solar Winds.
* `new_relic_api_key` (string): Applicable only for destination type: new_relic. API key provided by New Relic.
* `datadog_api_key` (string): Applicable only for destination type: datadog. API key provided by Datadog.

The functions below use the module's settings. Each is also a method of a client's
`client.siem_http_destination` resource, such as
`client.siem_http_destination.list(...)`,
which uses that client's configuration instead.


---

## List SIEM HTTP Destinations

```python
files_sdk.siem_http_destination.list()
```

### Parameters

* `cursor` (string): Used for pagination.  When a list request has more records available, cursors are provided in the response headers `X-Files-Cursor-Next` and `X-Files-Cursor-Prev`.  Send one of those cursor value here to resume an existing list from the next available record.  Note: many of our SDKs have iterator methods that will automatically handle cursor-based pagination.
* `per_page` (int64): Number of records to show per page.  (Max: 10000, 1,000 or less is recommended).


---

## Show SIEM HTTP Destination

```python
files_sdk.siem_http_destination.find(id)
```

### Parameters

* `id` (int64): Required - Siem Http Destination ID.


---

## Create SIEM HTTP Destination

```python
files_sdk.siem_http_destination.create({
  "name": "example",
  "additional_headers": {"Authorization": "Bearer YOUR_TOKEN"},
  "sending_active": True,
  "generic_payload_type": "example",
  "file_destination_path": "example",
  "file_format": "example",
  "file_interval_minutes": 1,
  "azure_dcr_immutable_id": "example",
  "azure_stream_name": "example",
  "azure_oauth_client_credentials_tenant_id": "example",
  "azure_oauth_client_credentials_client_id": "example",
  "qradar_username": "example",
  "action_send_enabled": True,
  "sftp_action_send_enabled": True,
  "ftp_action_send_enabled": True,
  "web_dav_action_send_enabled": True,
  "sync_send_enabled": True,
  "outbound_connection_send_enabled": True,
  "automation_send_enabled": True,
  "api_request_send_enabled": True,
  "public_hosting_request_send_enabled": True,
  "email_send_enabled": True,
  "exavault_api_request_send_enabled": True,
  "settings_change_send_enabled": True,
  "destination_type": "example",
  "destination_url": "example"
})
```

### Parameters

* `name` (string): Name for this Destination
* `additional_headers` (object): Additional HTTP Headers included in calls to the destination URL
* `sending_active` (boolean): Whether this SIEM HTTP Destination is currently being sent to or not
* `generic_payload_type` (string): Applicable only for destination type: generic. Indicates the type of HTTP body. Can be json_newline or json_array. json_newline is multiple log entries as JSON separated by newlines. json_array is a single JSON array containing multiple log entries as JSON.
* `file_destination_path` (string): Applicable only for destination type: file. Destination folder path on Files.com.
* `file_format` (string): Applicable only for destination type: file. Generated file format.
* `file_interval_minutes` (int64): Applicable only for destination type: file. Interval, in minutes, between file deliveries. Valid values are 5, 10, 15, 20, 30, 60, 90, 180, 240, 360.
* `splunk_token` (string): Applicable only for destination types: splunk, splunk_compatible. Authentication token for the destination.
* `crowdstrike_token` (string): Applicable only for destination type: crowdstrike. Authentication token provided by Crowdstrike.
* `azure_dcr_immutable_id` (string): Applicable only for destination types: azure, azure_legacy. Immutable ID of the Data Collection Rule.
* `azure_stream_name` (string): Applicable only for destination type: azure. Name of the stream in the DCR that represents the destination table.
* `azure_oauth_client_credentials_tenant_id` (string): Applicable only for destination types: azure, azure_legacy. Client Credentials OAuth Tenant ID.
* `azure_oauth_client_credentials_client_id` (string): Applicable only for destination types: azure, azure_legacy. Client Credentials OAuth Client ID.
* `azure_oauth_client_credentials_client_secret` (string): Applicable only for destination type: azure. Client Credentials OAuth Client Secret.
* `qradar_username` (string): Applicable only for destination type: qradar. Basic auth username provided by QRadar.
* `qradar_password` (string): Applicable only for destination type: qradar. Basic auth password provided by QRadar.
* `solar_winds_token` (string): Applicable only for destination type: solar_winds. Authentication token provided by Solar Winds.
* `new_relic_api_key` (string): Applicable only for destination type: new_relic. API key provided by New Relic.
* `datadog_api_key` (string): Applicable only for destination type: datadog. API key provided by Datadog.
* `action_send_enabled` (boolean): Whether or not sending is enabled for action logs.
* `sftp_action_send_enabled` (boolean): Whether or not sending is enabled for sftp_action logs.
* `ftp_action_send_enabled` (boolean): Whether or not sending is enabled for ftp_action logs.
* `web_dav_action_send_enabled` (boolean): Whether or not sending is enabled for web_dav_action logs.
* `sync_send_enabled` (boolean): Whether or not sending is enabled for sync logs.
* `outbound_connection_send_enabled` (boolean): Whether or not sending is enabled for outbound_connection logs.
* `automation_send_enabled` (boolean): Whether or not sending is enabled for automation logs.
* `api_request_send_enabled` (boolean): Whether or not sending is enabled for api_request logs.
* `public_hosting_request_send_enabled` (boolean): Whether or not sending is enabled for public_hosting_request logs.
* `email_send_enabled` (boolean): Whether or not sending is enabled for email logs.
* `exavault_api_request_send_enabled` (boolean): Whether or not sending is enabled for exavault_api_request logs.
* `settings_change_send_enabled` (boolean): Whether or not sending is enabled for settings_change logs.
* `destination_type` (string): Required - Destination Type
* `destination_url` (string): Destination Url. Changing this clears any saved tokens, keys, and passwords that are not provided with the change.


---

## send_test_entry SIEM HTTP Destination

```python
files_sdk.siem_http_destination.send_test_entry({
  "siem_http_destination_id": 1,
  "destination_type": "example",
  "destination_url": "example",
  "name": "example",
  "additional_headers": {"Authorization": "Bearer YOUR_TOKEN"},
  "sending_active": True,
  "generic_payload_type": "example",
  "file_destination_path": "example",
  "file_format": "example",
  "file_interval_minutes": 1,
  "azure_dcr_immutable_id": "example",
  "azure_stream_name": "example",
  "azure_oauth_client_credentials_tenant_id": "example",
  "azure_oauth_client_credentials_client_id": "example",
  "qradar_username": "example",
  "action_send_enabled": True,
  "sftp_action_send_enabled": True,
  "ftp_action_send_enabled": True,
  "web_dav_action_send_enabled": True,
  "sync_send_enabled": True,
  "outbound_connection_send_enabled": True,
  "automation_send_enabled": True,
  "api_request_send_enabled": True,
  "public_hosting_request_send_enabled": True,
  "email_send_enabled": True,
  "exavault_api_request_send_enabled": True,
  "settings_change_send_enabled": True
})
```

### Parameters

* `siem_http_destination_id` (int64): SIEM HTTP Destination ID
* `destination_type` (string): Destination Type
* `destination_url` (string): Destination Url. Changing this clears any saved tokens, keys, and passwords that are not provided with the change.
* `name` (string): Name for this Destination
* `additional_headers` (object): Additional HTTP Headers included in calls to the destination URL
* `sending_active` (boolean): Whether this SIEM HTTP Destination is currently being sent to or not
* `generic_payload_type` (string): Applicable only for destination type: generic. Indicates the type of HTTP body. Can be json_newline or json_array. json_newline is multiple log entries as JSON separated by newlines. json_array is a single JSON array containing multiple log entries as JSON.
* `file_destination_path` (string): Applicable only for destination type: file. Destination folder path on Files.com.
* `file_format` (string): Applicable only for destination type: file. Generated file format.
* `file_interval_minutes` (int64): Applicable only for destination type: file. Interval, in minutes, between file deliveries. Valid values are 5, 10, 15, 20, 30, 60, 90, 180, 240, 360.
* `splunk_token` (string): Applicable only for destination types: splunk, splunk_compatible. Authentication token for the destination.
* `crowdstrike_token` (string): Applicable only for destination type: crowdstrike. Authentication token provided by Crowdstrike.
* `azure_dcr_immutable_id` (string): Applicable only for destination types: azure, azure_legacy. Immutable ID of the Data Collection Rule.
* `azure_stream_name` (string): Applicable only for destination type: azure. Name of the stream in the DCR that represents the destination table.
* `azure_oauth_client_credentials_tenant_id` (string): Applicable only for destination types: azure, azure_legacy. Client Credentials OAuth Tenant ID.
* `azure_oauth_client_credentials_client_id` (string): Applicable only for destination types: azure, azure_legacy. Client Credentials OAuth Client ID.
* `azure_oauth_client_credentials_client_secret` (string): Applicable only for destination type: azure. Client Credentials OAuth Client Secret.
* `qradar_username` (string): Applicable only for destination type: qradar. Basic auth username provided by QRadar.
* `qradar_password` (string): Applicable only for destination type: qradar. Basic auth password provided by QRadar.
* `solar_winds_token` (string): Applicable only for destination type: solar_winds. Authentication token provided by Solar Winds.
* `new_relic_api_key` (string): Applicable only for destination type: new_relic. API key provided by New Relic.
* `datadog_api_key` (string): Applicable only for destination type: datadog. API key provided by Datadog.
* `action_send_enabled` (boolean): Whether or not sending is enabled for action logs.
* `sftp_action_send_enabled` (boolean): Whether or not sending is enabled for sftp_action logs.
* `ftp_action_send_enabled` (boolean): Whether or not sending is enabled for ftp_action logs.
* `web_dav_action_send_enabled` (boolean): Whether or not sending is enabled for web_dav_action logs.
* `sync_send_enabled` (boolean): Whether or not sending is enabled for sync logs.
* `outbound_connection_send_enabled` (boolean): Whether or not sending is enabled for outbound_connection logs.
* `automation_send_enabled` (boolean): Whether or not sending is enabled for automation logs.
* `api_request_send_enabled` (boolean): Whether or not sending is enabled for api_request logs.
* `public_hosting_request_send_enabled` (boolean): Whether or not sending is enabled for public_hosting_request logs.
* `email_send_enabled` (boolean): Whether or not sending is enabled for email logs.
* `exavault_api_request_send_enabled` (boolean): Whether or not sending is enabled for exavault_api_request logs.
* `settings_change_send_enabled` (boolean): Whether or not sending is enabled for settings_change logs.


---

## Update SIEM HTTP Destination

```python
files_sdk.siem_http_destination.update(id, {
  "name": "example",
  "additional_headers": {"Authorization": "Bearer YOUR_TOKEN"},
  "sending_active": True,
  "generic_payload_type": "example",
  "file_destination_path": "example",
  "file_format": "example",
  "file_interval_minutes": 1,
  "azure_dcr_immutable_id": "example",
  "azure_stream_name": "example",
  "azure_oauth_client_credentials_tenant_id": "example",
  "azure_oauth_client_credentials_client_id": "example",
  "qradar_username": "example",
  "action_send_enabled": True,
  "sftp_action_send_enabled": True,
  "ftp_action_send_enabled": True,
  "web_dav_action_send_enabled": True,
  "sync_send_enabled": True,
  "outbound_connection_send_enabled": True,
  "automation_send_enabled": True,
  "api_request_send_enabled": True,
  "public_hosting_request_send_enabled": True,
  "email_send_enabled": True,
  "exavault_api_request_send_enabled": True,
  "settings_change_send_enabled": True,
  "destination_type": "example",
  "destination_url": "example"
})
```

### Parameters

* `id` (int64): Required - Siem Http Destination ID.
* `name` (string): Name for this Destination
* `additional_headers` (object): Additional HTTP Headers included in calls to the destination URL
* `sending_active` (boolean): Whether this SIEM HTTP Destination is currently being sent to or not
* `generic_payload_type` (string): Applicable only for destination type: generic. Indicates the type of HTTP body. Can be json_newline or json_array. json_newline is multiple log entries as JSON separated by newlines. json_array is a single JSON array containing multiple log entries as JSON.
* `file_destination_path` (string): Applicable only for destination type: file. Destination folder path on Files.com.
* `file_format` (string): Applicable only for destination type: file. Generated file format.
* `file_interval_minutes` (int64): Applicable only for destination type: file. Interval, in minutes, between file deliveries. Valid values are 5, 10, 15, 20, 30, 60, 90, 180, 240, 360.
* `splunk_token` (string): Applicable only for destination types: splunk, splunk_compatible. Authentication token for the destination.
* `crowdstrike_token` (string): Applicable only for destination type: crowdstrike. Authentication token provided by Crowdstrike.
* `azure_dcr_immutable_id` (string): Applicable only for destination types: azure, azure_legacy. Immutable ID of the Data Collection Rule.
* `azure_stream_name` (string): Applicable only for destination type: azure. Name of the stream in the DCR that represents the destination table.
* `azure_oauth_client_credentials_tenant_id` (string): Applicable only for destination types: azure, azure_legacy. Client Credentials OAuth Tenant ID.
* `azure_oauth_client_credentials_client_id` (string): Applicable only for destination types: azure, azure_legacy. Client Credentials OAuth Client ID.
* `azure_oauth_client_credentials_client_secret` (string): Applicable only for destination type: azure. Client Credentials OAuth Client Secret.
* `qradar_username` (string): Applicable only for destination type: qradar. Basic auth username provided by QRadar.
* `qradar_password` (string): Applicable only for destination type: qradar. Basic auth password provided by QRadar.
* `solar_winds_token` (string): Applicable only for destination type: solar_winds. Authentication token provided by Solar Winds.
* `new_relic_api_key` (string): Applicable only for destination type: new_relic. API key provided by New Relic.
* `datadog_api_key` (string): Applicable only for destination type: datadog. API key provided by Datadog.
* `action_send_enabled` (boolean): Whether or not sending is enabled for action logs.
* `sftp_action_send_enabled` (boolean): Whether or not sending is enabled for sftp_action logs.
* `ftp_action_send_enabled` (boolean): Whether or not sending is enabled for ftp_action logs.
* `web_dav_action_send_enabled` (boolean): Whether or not sending is enabled for web_dav_action logs.
* `sync_send_enabled` (boolean): Whether or not sending is enabled for sync logs.
* `outbound_connection_send_enabled` (boolean): Whether or not sending is enabled for outbound_connection logs.
* `automation_send_enabled` (boolean): Whether or not sending is enabled for automation logs.
* `api_request_send_enabled` (boolean): Whether or not sending is enabled for api_request logs.
* `public_hosting_request_send_enabled` (boolean): Whether or not sending is enabled for public_hosting_request logs.
* `email_send_enabled` (boolean): Whether or not sending is enabled for email logs.
* `exavault_api_request_send_enabled` (boolean): Whether or not sending is enabled for exavault_api_request logs.
* `settings_change_send_enabled` (boolean): Whether or not sending is enabled for settings_change logs.
* `destination_type` (string): Destination Type
* `destination_url` (string): Destination Url. Changing this clears any saved tokens, keys, and passwords that are not provided with the change.


---

## Delete SIEM HTTP Destination

```python
files_sdk.siem_http_destination.delete(id)
```

### Parameters

* `id` (int64): Required - Siem Http Destination ID.


---

## Update SIEM HTTP Destination

```python
siem_http_destination = files_sdk.siem_http_destination.find(id)
siem_http_destination.update({
  "name": "example",
  "additional_headers": {"Authorization": "Bearer YOUR_TOKEN"},
  "sending_active": True,
  "generic_payload_type": "example",
  "file_destination_path": "example",
  "file_format": "example",
  "file_interval_minutes": 1,
  "azure_dcr_immutable_id": "example",
  "azure_stream_name": "example",
  "azure_oauth_client_credentials_tenant_id": "example",
  "azure_oauth_client_credentials_client_id": "example",
  "qradar_username": "example",
  "action_send_enabled": True,
  "sftp_action_send_enabled": True,
  "ftp_action_send_enabled": True,
  "web_dav_action_send_enabled": True,
  "sync_send_enabled": True,
  "outbound_connection_send_enabled": True,
  "automation_send_enabled": True,
  "api_request_send_enabled": True,
  "public_hosting_request_send_enabled": True,
  "email_send_enabled": True,
  "exavault_api_request_send_enabled": True,
  "settings_change_send_enabled": True,
  "destination_type": "example",
  "destination_url": "example"
})
```

### Parameters

* `id` (int64): Required - Siem Http Destination ID.
* `name` (string): Name for this Destination
* `additional_headers` (object): Additional HTTP Headers included in calls to the destination URL
* `sending_active` (boolean): Whether this SIEM HTTP Destination is currently being sent to or not
* `generic_payload_type` (string): Applicable only for destination type: generic. Indicates the type of HTTP body. Can be json_newline or json_array. json_newline is multiple log entries as JSON separated by newlines. json_array is a single JSON array containing multiple log entries as JSON.
* `file_destination_path` (string): Applicable only for destination type: file. Destination folder path on Files.com.
* `file_format` (string): Applicable only for destination type: file. Generated file format.
* `file_interval_minutes` (int64): Applicable only for destination type: file. Interval, in minutes, between file deliveries. Valid values are 5, 10, 15, 20, 30, 60, 90, 180, 240, 360.
* `splunk_token` (string): Applicable only for destination types: splunk, splunk_compatible. Authentication token for the destination.
* `crowdstrike_token` (string): Applicable only for destination type: crowdstrike. Authentication token provided by Crowdstrike.
* `azure_dcr_immutable_id` (string): Applicable only for destination types: azure, azure_legacy. Immutable ID of the Data Collection Rule.
* `azure_stream_name` (string): Applicable only for destination type: azure. Name of the stream in the DCR that represents the destination table.
* `azure_oauth_client_credentials_tenant_id` (string): Applicable only for destination types: azure, azure_legacy. Client Credentials OAuth Tenant ID.
* `azure_oauth_client_credentials_client_id` (string): Applicable only for destination types: azure, azure_legacy. Client Credentials OAuth Client ID.
* `azure_oauth_client_credentials_client_secret` (string): Applicable only for destination type: azure. Client Credentials OAuth Client Secret.
* `qradar_username` (string): Applicable only for destination type: qradar. Basic auth username provided by QRadar.
* `qradar_password` (string): Applicable only for destination type: qradar. Basic auth password provided by QRadar.
* `solar_winds_token` (string): Applicable only for destination type: solar_winds. Authentication token provided by Solar Winds.
* `new_relic_api_key` (string): Applicable only for destination type: new_relic. API key provided by New Relic.
* `datadog_api_key` (string): Applicable only for destination type: datadog. API key provided by Datadog.
* `action_send_enabled` (boolean): Whether or not sending is enabled for action logs.
* `sftp_action_send_enabled` (boolean): Whether or not sending is enabled for sftp_action logs.
* `ftp_action_send_enabled` (boolean): Whether or not sending is enabled for ftp_action logs.
* `web_dav_action_send_enabled` (boolean): Whether or not sending is enabled for web_dav_action logs.
* `sync_send_enabled` (boolean): Whether or not sending is enabled for sync logs.
* `outbound_connection_send_enabled` (boolean): Whether or not sending is enabled for outbound_connection logs.
* `automation_send_enabled` (boolean): Whether or not sending is enabled for automation logs.
* `api_request_send_enabled` (boolean): Whether or not sending is enabled for api_request logs.
* `public_hosting_request_send_enabled` (boolean): Whether or not sending is enabled for public_hosting_request logs.
* `email_send_enabled` (boolean): Whether or not sending is enabled for email logs.
* `exavault_api_request_send_enabled` (boolean): Whether or not sending is enabled for exavault_api_request logs.
* `settings_change_send_enabled` (boolean): Whether or not sending is enabled for settings_change logs.
* `destination_type` (string): Destination Type
* `destination_url` (string): Destination Url. Changing this clears any saved tokens, keys, and passwords that are not provided with the change.


---

## Delete SIEM HTTP Destination

```python
siem_http_destination = files_sdk.siem_http_destination.find(id)
siem_http_destination.delete()
```

### Parameters

* `id` (int64): Required - Siem Http Destination ID.
