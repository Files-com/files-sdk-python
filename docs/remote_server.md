# RemoteServer

## Example RemoteServer Object

The API sends each `RemoteServer` record as JSON, such as:

```json
{
  "id": 1,
  "disabled": true,
  "authentication_method": "password",
  "hostname": "remote-server.com",
  "remote_home_path": "/home/user1",
  "upload_staging_path": "/tmp/uploads",
  "allow_relative_paths": true,
  "name": "My Remote server",
  "description": "More information or notes about my server",
  "port": 1,
  "buffer_uploads": "example",
  "max_connections": 1,
  "pin_to_site_region": true,
  "pinned_region": "us-east-1",
  "remote_server_credential_id": 1,
  "s3_bucket": "my-bucket",
  "s3_region": "us-east-1",
  "s3_kms_key_id": "arn:aws:kms:us-east-1:111122223333:key/1234abcd-12ab-34cd-56ef-1234567890ab",
  "aws_access_key": "example",
  "s3_assume_role_arn": "example",
  "s3_assume_role_duration_seconds": 1,
  "s3_assume_role_external_id": "example",
  "server_certificate": "require_match",
  "server_host_key": "[public key]",
  "server_type": "s3",
  "site_admin_access": true,
  "effective_site_admin_access": true,
  "user_id": 1,
  "workspace_id": 1,
  "ssl": "if_available",
  "username": "user",
  "google_cloud_storage_bucket": "my-bucket",
  "google_cloud_storage_authentication_method": "json",
  "google_cloud_storage_oauth_scope": "https://www.googleapis.com/auth/devstorage.read_only",
  "google_cloud_storage_project_id": "my-project",
  "google_cloud_storage_s3_compatible_access_key": "example",
  "backblaze_b2_s3_endpoint": "s3.us-west-001.backblazeb2.com",
  "backblaze_b2_bucket": "my-bucket",
  "wasabi_bucket": "my-bucket",
  "wasabi_region": "us-west-1",
  "wasabi_access_key": "example",
  "auth_status": "in_setup",
  "auth_account_name": "me@example.com",
  "one_drive_account_type": "personal",
  "sharepoint_tenant_id": "00000000-0000-0000-0000-000000000000",
  "sharepoint_client_id": "00000000-0000-0000-0000-000000000000",
  "sharepoint_app_authentication": true,
  "sharepoint_app_credential_type": "secret",
  "sharepoint_site_url": "https://example.sharepoint.com/sites/accounting",
  "azure_blob_storage_account": "storage-account-name",
  "azure_blob_storage_container": "container-name",
  "azure_blob_storage_hierarchical_namespace": true,
  "azure_blob_storage_dns_suffix": "usgovcloudapi.net",
  "azure_files_storage_account": "storage-account-name",
  "azure_files_storage_share_name": "share-name",
  "azure_files_storage_dns_suffix": "file.core.windows.net",
  "s3_compatible_bucket": "my-bucket",
  "s3_compatible_endpoint": "mys3platform.com",
  "s3_compatible_region": "us-east-1",
  "s3_compatible_virtual_hosted_style": true,
  "s3_compatible_access_key": "example",
  "enable_dedicated_ips": true,
  "custom_domain_id": 1,
  "outbound_ip_addresses": [
    "203.0.113.1",
    "203.0.113.2"
  ],
  "files_agent_permission_set": "read_write",
  "files_agent_root": "example",
  "files_agent_version": "example",
  "files_agent_up_to_date": true,
  "files_agent_latest_version": "example",
  "files_agent_supports_push_updates": true,
  "direct_transfer_available": true,
  "outbound_agent_id": 1,
  "filebase_bucket": "my-bucket",
  "filebase_access_key": "example",
  "files_api_key_prefix": "example",
  "cloudflare_bucket": "my-bucket",
  "cloudflare_access_key": "example",
  "cloudflare_endpoint": "https://<ACCOUNT_ID>.r2.cloudflarestorage.com",
  "dropbox_teams": true,
  "linode_bucket": "my-bucket",
  "linode_access_key": "example",
  "linode_region": "us-east-1",
  "supports_versioning": false
}
```

* `id` (int64): Remote Server ID
* `disabled` (boolean): If true, this Remote Server is disabled. Updating it clears this flag, except for retired Agent v1 records, which remain disabled.
* `authentication_method` (string): Type of authentication method to use
* `hostname` (string): Hostname or IP address. For Agent Remote Servers, the Agent reports the hostname it connects from at each registration, replacing the stored value. This field is not included in the generated Agent configuration file. Setting it on Create or Update does not change the running Agent. Except for Agent Remote Servers, changing this clears any saved credentials that are not provided with the change.
* `remote_home_path` (string): Initial home folder on remote server
* `upload_staging_path` (string): Upload staging path.  Applies to SFTP only.  If a path is provided here, files will first be uploaded to this path on the remote folder and the moved into the final correct path via an SFTP move command.  This is required by some remote MFT systems to emulate atomic uploads, which are otherwise not supoprted by SFTP.
* `allow_relative_paths` (boolean): Allow relative paths in SFTP. If true, paths will not be forced to be absolute, allowing operations relative to the user's home directory.
* `name` (string): Internal name for your reference
* `description` (string): Internal description for your reference
* `port` (int64): Port for remote server. For Agent Remote Servers, the Agent reports its downstream proxy port at each registration, replacing the stored value. This field is not included in the generated Agent configuration file. Setting it on Create or Update does not change the running Agent.
* `buffer_uploads` (string): If set to always, uploads to this server will be uploaded first to Files.com before being sent to the remote server. This can improve performance in certain access patterns, such as high-latency connections.  It will cause data to be temporarily stored in Files.com. If set to auto, we will perform this optimization if we believe it to be a benefit in a given situation.
* `max_connections` (int64): Max number of parallel connections.  Ignored for S3 connections (we will parallelize these as much as possible).
* `pin_to_site_region` (boolean): If true, we will ensure that all communications with this remote server are made through the primary region of the site.  This setting can also be overridden by a site-wide setting which will force it to true.
* `pinned_region` (string): If set, all communications with this remote server are made through the provided region.
* `remote_server_credential_id` (int64): ID of Remote Server Credential, if applicable. Except for Agent Remote Servers, changing where the Remote Server connects clears this unless it is provided with the change.
* `s3_bucket` (string): S3 bucket name
* `s3_region` (string): S3 region
* `s3_kms_key_id` (string): ARN of the AWS KMS key that encrypts files written to the bucket (SSE-KMS). Leave blank unless your bucket requires a specific key.
* `aws_access_key` (string): AWS Access Key.
* `s3_assume_role_arn` (string): AWS IAM Role ARN for AssumeRole authentication.
* `s3_assume_role_duration_seconds` (int64): Session duration in seconds for AssumeRole authentication (900-43200).
* `s3_assume_role_external_id` (string): External ID for AssumeRole authentication.
* `server_certificate` (string): Remote server certificate
* `server_host_key` (string): Pinned SSH host key or OpenSSH host certificate for SFTP. If omitted, Files.com detects and stores a host key, preferring plain keys over certificates. With `server_certificate=require_match` (the default), the server must present the exact pinned key or certificate and prove it holds the matching private key. A pinned certificate is compared in full, so renewal can require updating `server_host_key` even when its underlying key is unchanged. Files.com does not check certificate CA signatures, principals, or validity periods. Certificate expiration alone does not end the pin. Update `server_host_key` to replace the pin.
* `server_type` (string): Remote server type.
* `site_admin_access` (boolean): Owner's preference for administrator access to this user-owned Remote Server. Null uses the Site policy's default. Only the owner may change it when the Site policy allows user choice.
* `effective_site_admin_access` (boolean): Whether Site and Workspace Administrators can access this Remote Server under the current Site policy.
* `user_id` (int64): ID of the Integration-Centric user who owns this personal Remote Server, if any. Connections created by Site and Workspace Administrators have no owner.
* `workspace_id` (int64): Workspace ID (0 for default workspace)
* `ssl` (string): Should we require SSL?
* `username` (string): Remote server username.
* `google_cloud_storage_bucket` (string): Google Cloud Storage: Bucket Name
* `google_cloud_storage_authentication_method` (string): Google Cloud Storage: Authentication method. Can be json, hmac, or oauth.
* `google_cloud_storage_oauth_scope` (string): Google Cloud Storage: OAuth scope. Can be https://www.googleapis.com/auth/devstorage.read_only or https://www.googleapis.com/auth/devstorage.read_write.
* `google_cloud_storage_project_id` (string): Google Cloud Storage: Project ID
* `google_cloud_storage_s3_compatible_access_key` (string): Google Cloud Storage: S3-compatible Access Key.
* `backblaze_b2_s3_endpoint` (string): Backblaze B2 Cloud Storage: S3 Endpoint
* `backblaze_b2_bucket` (string): Backblaze B2 Cloud Storage: Bucket name
* `wasabi_bucket` (string): Wasabi: Bucket name
* `wasabi_region` (string): Wasabi: Region
* `wasabi_access_key` (string): Wasabi: Access Key.
* `auth_status` (string): Either `in_setup` or `complete`
* `auth_account_name` (string): Describes the authorized account
* `one_drive_account_type` (string): OneDrive: Either personal or business_other account types
* `sharepoint_tenant_id` (string): SharePoint: Microsoft Entra tenant ID for app-only authentication.
* `sharepoint_client_id` (string): SharePoint: Microsoft Entra application client ID for app-only authentication.
* `sharepoint_app_authentication` (boolean): SharePoint: If true, this remote server uses Microsoft Entra app-only authentication.
* `sharepoint_app_credential_type` (string): SharePoint: App-only credential type. Either secret or certificate.
* `sharepoint_site_url` (string): SharePoint: Site URL to scope app-only authentication to a single site. Leave blank to browse all sites.
* `azure_blob_storage_account` (string): Azure Blob Storage: Account name. Changing this clears any saved credentials that are not provided with the change.
* `azure_blob_storage_container` (string): Azure Blob Storage: Container name
* `azure_blob_storage_hierarchical_namespace` (boolean): Azure Blob Storage: Does the storage account has hierarchical namespace feature enabled?
* `azure_blob_storage_dns_suffix` (string): Azure Blob Storage: Custom DNS suffix. Changing this clears any saved credentials that are not provided with the change.
* `azure_files_storage_account` (string): Azure Files: Storage Account name. Changing this clears any saved credentials that are not provided with the change.
* `azure_files_storage_share_name` (string): Azure Files:  Storage Share name
* `azure_files_storage_dns_suffix` (string): Azure Files: Custom DNS suffix. Changing this clears any saved credentials that are not provided with the change.
* `s3_compatible_bucket` (string): S3-compatible: Bucket name
* `s3_compatible_endpoint` (string): S3-compatible: endpoint. Changing this clears any saved credentials that are not provided with the change.
* `s3_compatible_region` (string): S3-compatible: region
* `s3_compatible_virtual_hosted_style` (boolean): S3-compatible: If true, use virtual-hosted-style URLs instead of path-style URLs
* `s3_compatible_access_key` (string): S3-compatible: Access Key
* `enable_dedicated_ips` (boolean): `true` if remote server only accepts connections from dedicated IPs
* `custom_domain_id` (int64): Custom Domain ID whose dedicated IP addresses are selected when this Remote Server uses dedicated IPs. Must be available to this Remote Server's workspace. Requires enable_dedicated_ips and cannot be combined with an outbound Agent. Set to null to use the site's default dedicated IPs.
* `outbound_ip_addresses` (array(string)): Current eligible public IP addresses for the selected Custom Domain. Any address in this list may originate a connection. Empty when no domain is selected or its configuration is unavailable. Only included in responses for a single Remote Server.
* `files_agent_permission_set` (string): Agent file permissions: `read_only`, `write_only`, or `read_write`. Files.com writes this value as `permission_set` in the configuration file generated for this Remote Server. Setting it on Create or Update changes the generated file, not a running Agent. The Agent enforces the permissions in its local configuration file, controlled by the host's system administrator, and reports them at registration, replacing the stored value.
* `files_agent_root` (string): Agent local root path. Files.com writes this value as `root` in the configuration file generated for this Remote Server. Setting it on Create or Update changes the generated file, not a running Agent. The Agent enforces the root in its local configuration file, controlled by the host's system administrator, and reports it at registration, replacing the stored value.
* `files_agent_version` (string): Files.com Agent version reported by the Agent at each registration, replacing the stored value. This field is not included in the generated Agent configuration file. Setting it on Create or Update does not update the running Agent.
* `files_agent_up_to_date` (boolean): If true, the Files Agent is up to date.
* `files_agent_latest_version` (string): Latest available Files Agent version
* `files_agent_supports_push_updates` (boolean): Files Agent supports receiving push updates
* `direct_transfer_available` (boolean): Whether the Files Agent Proxy recently validated a direct transfer connection. `true` means a direct connection was recently validated (actual availability can vary by client network), `false` means direct transfers are enabled but not currently available, and `null` means direct transfers are disabled or unsupported. Only provided for a connected Files Agent when showing a single Remote Server.
* `outbound_agent_id` (int64): Route traffic to outbound on a files-agent. Changing this clears any saved credentials that are not provided with the change. OAuth accounts must be reconnected after the change is saved.
* `filebase_bucket` (string): Filebase: Bucket name
* `filebase_access_key` (string): Filebase: Access Key.
* `files_api_key_prefix` (string): Files.com direct link: paired API key prefix.
* `cloudflare_bucket` (string): Cloudflare: Bucket name
* `cloudflare_access_key` (string): Cloudflare: Access Key.
* `cloudflare_endpoint` (string): Cloudflare: endpoint. Changing this clears any saved credentials that are not provided with the change.
* `dropbox_teams` (boolean): Dropbox: If true, list Team folders in root?
* `linode_bucket` (string): Linode: Bucket name
* `linode_access_key` (string): Linode: Access Key
* `linode_region` (string): Linode: region
* `supports_versioning` (boolean): If true, this remote server supports file versioning. This value is determined automatically by Files.com.
* `password` (string): Password, if needed.
* `private_key` (string): Private key, if needed.
* `private_key_passphrase` (string): Passphrase for private key if needed.
* `reset_authentication` (boolean): Reset authenticated account?
* `sharepoint_client_certificate` (string): SharePoint: PEM-encoded certificate and unencrypted private key for app-only authentication.
* `sharepoint_client_secret` (string): SharePoint: Microsoft Entra application client secret for app-only authentication.
* `ssl_certificate` (string): SSL client certificate.
* `aws_secret_key` (string): AWS: secret key.
* `azure_blob_storage_access_key` (string): Azure Blob Storage: Access Key
* `azure_blob_storage_sas_token` (string): Azure Blob Storage: Shared Access Signature (SAS) token
* `azure_files_storage_access_key` (string): Azure File Storage: Access Key
* `azure_files_storage_sas_token` (string): Azure File Storage: Shared Access Signature (SAS) token
* `backblaze_b2_application_key` (string): Backblaze B2 Cloud Storage: applicationKey
* `backblaze_b2_key_id` (string): Backblaze B2 Cloud Storage: keyID
* `cloudflare_secret_key` (string): Cloudflare: Secret Key
* `filebase_secret_key` (string): Filebase: Secret Key
* `google_cloud_storage_credentials_json` (string): Google Cloud Storage: JSON file that contains the private key. To generate see https://cloud.google.com/storage/docs/json_api/v1/how-tos/authorizing#APIKey
* `google_cloud_storage_s3_compatible_secret_key` (string): Google Cloud Storage: S3-compatible secret key
* `linode_secret_key` (string): Linode: Secret Key
* `s3_compatible_secret_key` (string): S3-compatible: Secret Key
* `wasabi_secret_key` (string): Wasabi: Secret Key
* `files_api_key` (string): Files.com direct link: API key used once to pair the remote server.

The functions below use the module's settings. Each is also a method of a client's
`client.remote_server` resource, such as
`client.remote_server.list(...)`,
which uses that client's configuration instead.


---

## List Remote Servers

```python
files_sdk.remote_server.list({
  "user_id": 1
})
```

### Parameters

* `user_id` (int64): User ID.  Provide a value of `0` to operate the current session's user.
* `cursor` (string): Used for pagination.  When a list request has more records available, cursors are provided in the response headers `X-Files-Cursor-Next` and `X-Files-Cursor-Prev`.  Send one of those cursor value here to resume an existing list from the next available record.  Note: many of our SDKs have iterator methods that will automatically handle cursor-based pagination.
* `per_page` (int64): Number of records to show per page.  (Max: 10000, 1,000 or less is recommended).
* `sort_by` (object): If set, sort records by the specified field in either `asc` or `desc` direction. Valid fields are `workspace_id`, `name`, `server_type`, `backblaze_b2_bucket`, `google_cloud_storage_bucket`, `wasabi_bucket`, `s3_bucket`, `azure_blob_storage_container`, `azure_files_storage_share_name`, `s3_compatible_bucket`, `filebase_bucket`, `cloudflare_bucket` or `linode_bucket`.
* `filter` (object): If set, return records where the specified field is equal to the supplied value. Valid fields are `name`, `server_type`, `workspace_id`, `backblaze_b2_bucket`, `google_cloud_storage_bucket`, `wasabi_bucket`, `s3_bucket`, `azure_blob_storage_container`, `azure_files_storage_share_name`, `s3_compatible_bucket`, `filebase_bucket`, `cloudflare_bucket` or `linode_bucket`. Valid field combinations are `[ server_type, name ]`, `[ workspace_id, name ]`, `[ backblaze_b2_bucket, name ]`, `[ google_cloud_storage_bucket, name ]`, `[ wasabi_bucket, name ]`, `[ s3_bucket, name ]`, `[ azure_blob_storage_container, name ]`, `[ azure_files_storage_share_name, name ]`, `[ s3_compatible_bucket, name ]`, `[ filebase_bucket, name ]`, `[ cloudflare_bucket, name ]`, `[ linode_bucket, name ]`, `[ workspace_id, server_type ]` or `[ workspace_id, server_type, name ]`.
* `filter_prefix` (object): If set, return records where the specified field is prefixed by the supplied value. Valid fields are `name`, `backblaze_b2_bucket`, `google_cloud_storage_bucket`, `wasabi_bucket`, `s3_bucket`, `azure_blob_storage_container`, `azure_files_storage_share_name`, `s3_compatible_bucket`, `filebase_bucket`, `cloudflare_bucket` or `linode_bucket`. Valid field combinations are `[ backblaze_b2_bucket, name ]`, `[ google_cloud_storage_bucket, name ]`, `[ wasabi_bucket, name ]`, `[ s3_bucket, name ]`, `[ azure_blob_storage_container, name ]`, `[ azure_files_storage_share_name, name ]`, `[ s3_compatible_bucket, name ]`, `[ filebase_bucket, name ]`, `[ cloudflare_bucket, name ]` or `[ linode_bucket, name ]`.


---

## Show Remote Server

```python
files_sdk.remote_server.find(id)
```

### Parameters

* `id` (int64): Required - Remote Server ID.


---

## List Files.com Agent nodes

```python
files_sdk.remote_server.agent_nodes(id)
```

### Parameters

* `id` (int64): Required - Remote Server ID.


---

## Download configuration file (required for some Remote Server integrations, such as the Files.com Agent)

```python
files_sdk.remote_server.find_configuration_file(id)
```

### Parameters

* `id` (int64): Required - Remote Server ID.


---

## Create Remote Server

```python
files_sdk.remote_server.create({
  "user_id": 1,
  "reset_authentication": False,
  "allow_relative_paths": True,
  "aws_access_key": "example",
  "azure_blob_storage_account": "storage-account-name",
  "azure_blob_storage_container": "container-name",
  "azure_blob_storage_dns_suffix": "usgovcloudapi.net",
  "azure_blob_storage_hierarchical_namespace": True,
  "azure_files_storage_account": "storage-account-name",
  "azure_files_storage_dns_suffix": "file.core.windows.net",
  "azure_files_storage_share_name": "share-name",
  "backblaze_b2_bucket": "my-bucket",
  "backblaze_b2_s3_endpoint": "s3.us-west-001.backblazeb2.com",
  "buffer_uploads": "example",
  "cloudflare_access_key": "example",
  "cloudflare_bucket": "my-bucket",
  "cloudflare_endpoint": "https://<ACCOUNT_ID>.r2.cloudflarestorage.com",
  "description": "More information or notes about my server",
  "dropbox_teams": True,
  "enable_dedicated_ips": True,
  "filebase_access_key": "example",
  "filebase_bucket": "my-bucket",
  "files_agent_permission_set": "read_write",
  "files_agent_root": "example",
  "files_agent_version": "example",
  "outbound_agent_id": 1,
  "custom_domain_id": 1,
  "google_cloud_storage_authentication_method": "json",
  "google_cloud_storage_bucket": "my-bucket",
  "google_cloud_storage_oauth_scope": "https://www.googleapis.com/auth/devstorage.read_only",
  "google_cloud_storage_project_id": "my-project",
  "google_cloud_storage_s3_compatible_access_key": "example",
  "hostname": "remote-server.com",
  "linode_access_key": "example",
  "linode_bucket": "my-bucket",
  "linode_region": "us-east-1",
  "max_connections": 1,
  "name": "My Remote server",
  "one_drive_account_type": "personal",
  "pin_to_site_region": True,
  "port": 1,
  "upload_staging_path": "/tmp/uploads",
  "remote_server_credential_id": 1,
  "s3_assume_role_arn": "example",
  "s3_assume_role_duration_seconds": 1,
  "s3_bucket": "my-bucket",
  "s3_compatible_access_key": "example",
  "s3_compatible_bucket": "my-bucket",
  "s3_compatible_endpoint": "mys3platform.com",
  "s3_compatible_region": "us-east-1",
  "s3_compatible_virtual_hosted_style": True,
  "s3_kms_key_id": "arn:aws:kms:us-east-1:111122223333:key/1234abcd-12ab-34cd-56ef-1234567890ab",
  "s3_region": "us-east-1",
  "server_certificate": "require_match",
  "server_host_key": "[public key]",
  "server_type": "s3",
  "site_admin_access": True,
  "sharepoint_client_id": "00000000-0000-0000-0000-000000000000",
  "sharepoint_site_url": "https://example.sharepoint.com/sites/accounting",
  "sharepoint_tenant_id": "00000000-0000-0000-0000-000000000000",
  "ssl": "if_available",
  "username": "user",
  "wasabi_access_key": "example",
  "wasabi_bucket": "my-bucket",
  "wasabi_region": "us-west-1",
  "workspace_id": 0
})
```

### Parameters

* `user_id` (int64): User ID.  Provide a value of `0` to operate the current session's user.
* `password` (string): Password, if needed.
* `private_key` (string): Private key, if needed.
* `private_key_passphrase` (string): Passphrase for private key if needed.
* `reset_authentication` (boolean): Reset authenticated account?
* `sharepoint_client_certificate` (string): SharePoint: PEM-encoded certificate and unencrypted private key for app-only authentication.
* `sharepoint_client_secret` (string): SharePoint: Microsoft Entra application client secret for app-only authentication.
* `ssl_certificate` (string): SSL client certificate.
* `aws_secret_key` (string): AWS: secret key.
* `azure_blob_storage_access_key` (string): Azure Blob Storage: Access Key
* `azure_blob_storage_sas_token` (string): Azure Blob Storage: Shared Access Signature (SAS) token
* `azure_files_storage_access_key` (string): Azure File Storage: Access Key
* `azure_files_storage_sas_token` (string): Azure File Storage: Shared Access Signature (SAS) token
* `backblaze_b2_application_key` (string): Backblaze B2 Cloud Storage: applicationKey
* `backblaze_b2_key_id` (string): Backblaze B2 Cloud Storage: keyID
* `cloudflare_secret_key` (string): Cloudflare: Secret Key
* `filebase_secret_key` (string): Filebase: Secret Key
* `google_cloud_storage_credentials_json` (string): Google Cloud Storage: JSON file that contains the private key. To generate see https://cloud.google.com/storage/docs/json_api/v1/how-tos/authorizing#APIKey
* `google_cloud_storage_s3_compatible_secret_key` (string): Google Cloud Storage: S3-compatible secret key
* `linode_secret_key` (string): Linode: Secret Key
* `s3_compatible_secret_key` (string): S3-compatible: Secret Key
* `wasabi_secret_key` (string): Wasabi: Secret Key
* `allow_relative_paths` (boolean): Allow relative paths in SFTP. If true, paths will not be forced to be absolute, allowing operations relative to the user's home directory.
* `aws_access_key` (string): AWS Access Key.
* `azure_blob_storage_account` (string): Azure Blob Storage: Account name. Changing this clears any saved credentials that are not provided with the change.
* `azure_blob_storage_container` (string): Azure Blob Storage: Container name
* `azure_blob_storage_dns_suffix` (string): Azure Blob Storage: Custom DNS suffix. Changing this clears any saved credentials that are not provided with the change.
* `azure_blob_storage_hierarchical_namespace` (boolean): Azure Blob Storage: Does the storage account has hierarchical namespace feature enabled?
* `azure_files_storage_account` (string): Azure Files: Storage Account name. Changing this clears any saved credentials that are not provided with the change.
* `azure_files_storage_dns_suffix` (string): Azure Files: Custom DNS suffix. Changing this clears any saved credentials that are not provided with the change.
* `azure_files_storage_share_name` (string): Azure Files:  Storage Share name
* `backblaze_b2_bucket` (string): Backblaze B2 Cloud Storage: Bucket name
* `backblaze_b2_s3_endpoint` (string): Backblaze B2 Cloud Storage: S3 Endpoint
* `buffer_uploads` (string): If set to always, uploads to this server will be uploaded first to Files.com before being sent to the remote server. This can improve performance in certain access patterns, such as high-latency connections.  It will cause data to be temporarily stored in Files.com. If set to auto, we will perform this optimization if we believe it to be a benefit in a given situation.
* `cloudflare_access_key` (string): Cloudflare: Access Key.
* `cloudflare_bucket` (string): Cloudflare: Bucket name
* `cloudflare_endpoint` (string): Cloudflare: endpoint. Changing this clears any saved credentials that are not provided with the change.
* `description` (string): Internal description for your reference
* `dropbox_teams` (boolean): Dropbox: If true, list Team folders in root?
* `enable_dedicated_ips` (boolean): `true` if remote server only accepts connections from dedicated IPs
* `filebase_access_key` (string): Filebase: Access Key.
* `filebase_bucket` (string): Filebase: Bucket name
* `files_api_key` (string): Files.com direct link: API key used once to pair the remote server.
* `files_agent_permission_set` (string): Agent file permissions: `read_only`, `write_only`, or `read_write`. Files.com writes this value as `permission_set` in the configuration file generated for this Remote Server. Setting it on Create or Update changes the generated file, not a running Agent. The Agent enforces the permissions in its local configuration file, controlled by the host's system administrator, and reports them at registration, replacing the stored value.
* `files_agent_root` (string): Agent local root path. Files.com writes this value as `root` in the configuration file generated for this Remote Server. Setting it on Create or Update changes the generated file, not a running Agent. The Agent enforces the root in its local configuration file, controlled by the host's system administrator, and reports it at registration, replacing the stored value.
* `files_agent_version` (string): Files.com Agent version reported by the Agent at each registration, replacing the stored value. This field is not included in the generated Agent configuration file. Setting it on Create or Update does not update the running Agent.
* `outbound_agent_id` (int64): Route traffic to outbound on a files-agent. Changing this clears any saved credentials that are not provided with the change. OAuth accounts must be reconnected after the change is saved.
* `custom_domain_id` (int64): Custom Domain ID whose dedicated IP addresses are selected when this Remote Server uses dedicated IPs. Must be available to this Remote Server's workspace. Requires enable_dedicated_ips and cannot be combined with an outbound Agent. Set to null to use the site's default dedicated IPs.
* `google_cloud_storage_authentication_method` (string): Google Cloud Storage: Authentication method. Can be json, hmac, or oauth.
* `google_cloud_storage_bucket` (string): Google Cloud Storage: Bucket Name
* `google_cloud_storage_oauth_scope` (string): Google Cloud Storage: OAuth scope. Can be https://www.googleapis.com/auth/devstorage.read_only or https://www.googleapis.com/auth/devstorage.read_write.
* `google_cloud_storage_project_id` (string): Google Cloud Storage: Project ID
* `google_cloud_storage_s3_compatible_access_key` (string): Google Cloud Storage: S3-compatible Access Key.
* `hostname` (string): Hostname or IP address. For Agent Remote Servers, the Agent reports the hostname it connects from at each registration, replacing the stored value. This field is not included in the generated Agent configuration file. Setting it on Create or Update does not change the running Agent. Except for Agent Remote Servers, changing this clears any saved credentials that are not provided with the change.
* `linode_access_key` (string): Linode: Access Key
* `linode_bucket` (string): Linode: Bucket name
* `linode_region` (string): Linode: region
* `max_connections` (int64): Max number of parallel connections.  Ignored for S3 connections (we will parallelize these as much as possible).
* `name` (string): Internal name for your reference
* `one_drive_account_type` (string): OneDrive: Either personal or business_other account types
* `pin_to_site_region` (boolean): If true, we will ensure that all communications with this remote server are made through the primary region of the site.  This setting can also be overridden by a site-wide setting which will force it to true.
* `port` (int64): Port for remote server. For Agent Remote Servers, the Agent reports its downstream proxy port at each registration, replacing the stored value. This field is not included in the generated Agent configuration file. Setting it on Create or Update does not change the running Agent.
* `upload_staging_path` (string): Upload staging path.  Applies to SFTP only.  If a path is provided here, files will first be uploaded to this path on the remote folder and the moved into the final correct path via an SFTP move command.  This is required by some remote MFT systems to emulate atomic uploads, which are otherwise not supoprted by SFTP.
* `remote_server_credential_id` (int64): ID of Remote Server Credential, if applicable. Except for Agent Remote Servers, changing where the Remote Server connects clears this unless it is provided with the change.
* `s3_assume_role_arn` (string): AWS IAM Role ARN for AssumeRole authentication.
* `s3_assume_role_duration_seconds` (int64): Session duration in seconds for AssumeRole authentication (900-43200).
* `s3_bucket` (string): S3 bucket name
* `s3_compatible_access_key` (string): S3-compatible: Access Key
* `s3_compatible_bucket` (string): S3-compatible: Bucket name
* `s3_compatible_endpoint` (string): S3-compatible: endpoint. Changing this clears any saved credentials that are not provided with the change.
* `s3_compatible_region` (string): S3-compatible: region
* `s3_compatible_virtual_hosted_style` (boolean): S3-compatible: If true, use virtual-hosted-style URLs instead of path-style URLs
* `s3_kms_key_id` (string): ARN of the AWS KMS key that encrypts files written to the bucket (SSE-KMS). Leave blank unless your bucket requires a specific key.
* `s3_region` (string): S3 region
* `server_certificate` (string): Remote server certificate
* `server_host_key` (string): Pinned SSH host key or OpenSSH host certificate for SFTP. If omitted, Files.com detects and stores a host key, preferring plain keys over certificates. With `server_certificate=require_match` (the default), the server must present the exact pinned key or certificate and prove it holds the matching private key. A pinned certificate is compared in full, so renewal can require updating `server_host_key` even when its underlying key is unchanged. Files.com does not check certificate CA signatures, principals, or validity periods. Certificate expiration alone does not end the pin. Update `server_host_key` to replace the pin.
* `server_type` (string): Remote server type.
* `site_admin_access` (boolean): Owner's preference for administrator access to this user-owned Remote Server. Null uses the Site policy's default. Only the owner may change it when the Site policy allows user choice.
* `sharepoint_client_id` (string): SharePoint: Microsoft Entra application client ID for app-only authentication.
* `sharepoint_site_url` (string): SharePoint: Site URL to scope app-only authentication to a single site. Leave blank to browse all sites.
* `sharepoint_tenant_id` (string): SharePoint: Microsoft Entra tenant ID for app-only authentication.
* `ssl` (string): Should we require SSL?
* `username` (string): Remote server username.
* `wasabi_access_key` (string): Wasabi: Access Key.
* `wasabi_bucket` (string): Wasabi: Bucket name
* `wasabi_region` (string): Wasabi: Region
* `workspace_id` (int64): Workspace ID (0 for default workspace)


---

## Push update to Files Agent

```python
files_sdk.remote_server.agent_push_update(id)
```

### Parameters

* `id` (int64): Required - Remote Server ID.


---

## Update Remote Server

```python
files_sdk.remote_server.update(id, {
  "reset_authentication": False,
  "allow_relative_paths": True,
  "aws_access_key": "example",
  "azure_blob_storage_account": "storage-account-name",
  "azure_blob_storage_container": "container-name",
  "azure_blob_storage_dns_suffix": "usgovcloudapi.net",
  "azure_blob_storage_hierarchical_namespace": True,
  "azure_files_storage_account": "storage-account-name",
  "azure_files_storage_dns_suffix": "file.core.windows.net",
  "azure_files_storage_share_name": "share-name",
  "backblaze_b2_bucket": "my-bucket",
  "backblaze_b2_s3_endpoint": "s3.us-west-001.backblazeb2.com",
  "buffer_uploads": "example",
  "cloudflare_access_key": "example",
  "cloudflare_bucket": "my-bucket",
  "cloudflare_endpoint": "https://<ACCOUNT_ID>.r2.cloudflarestorage.com",
  "description": "More information or notes about my server",
  "dropbox_teams": True,
  "enable_dedicated_ips": True,
  "filebase_access_key": "example",
  "filebase_bucket": "my-bucket",
  "files_agent_permission_set": "read_write",
  "files_agent_root": "example",
  "files_agent_version": "example",
  "outbound_agent_id": 1,
  "custom_domain_id": 1,
  "google_cloud_storage_authentication_method": "json",
  "google_cloud_storage_bucket": "my-bucket",
  "google_cloud_storage_oauth_scope": "https://www.googleapis.com/auth/devstorage.read_only",
  "google_cloud_storage_project_id": "my-project",
  "google_cloud_storage_s3_compatible_access_key": "example",
  "hostname": "remote-server.com",
  "linode_access_key": "example",
  "linode_bucket": "my-bucket",
  "linode_region": "us-east-1",
  "max_connections": 1,
  "name": "My Remote server",
  "one_drive_account_type": "personal",
  "pin_to_site_region": True,
  "port": 1,
  "upload_staging_path": "/tmp/uploads",
  "remote_server_credential_id": 1,
  "s3_assume_role_arn": "example",
  "s3_assume_role_duration_seconds": 1,
  "s3_bucket": "my-bucket",
  "s3_compatible_access_key": "example",
  "s3_compatible_bucket": "my-bucket",
  "s3_compatible_endpoint": "mys3platform.com",
  "s3_compatible_region": "us-east-1",
  "s3_compatible_virtual_hosted_style": True,
  "s3_kms_key_id": "arn:aws:kms:us-east-1:111122223333:key/1234abcd-12ab-34cd-56ef-1234567890ab",
  "s3_region": "us-east-1",
  "server_certificate": "require_match",
  "server_host_key": "[public key]",
  "server_type": "s3",
  "site_admin_access": True,
  "sharepoint_client_id": "00000000-0000-0000-0000-000000000000",
  "sharepoint_site_url": "https://example.sharepoint.com/sites/accounting",
  "sharepoint_tenant_id": "00000000-0000-0000-0000-000000000000",
  "ssl": "if_available",
  "username": "user",
  "wasabi_access_key": "example",
  "wasabi_bucket": "my-bucket",
  "wasabi_region": "us-west-1"
})
```

### Parameters

* `id` (int64): Required - Remote Server ID.
* `password` (string): Password, if needed.
* `private_key` (string): Private key, if needed.
* `private_key_passphrase` (string): Passphrase for private key if needed.
* `reset_authentication` (boolean): Reset authenticated account?
* `sharepoint_client_certificate` (string): SharePoint: PEM-encoded certificate and unencrypted private key for app-only authentication.
* `sharepoint_client_secret` (string): SharePoint: Microsoft Entra application client secret for app-only authentication.
* `ssl_certificate` (string): SSL client certificate.
* `aws_secret_key` (string): AWS: secret key.
* `azure_blob_storage_access_key` (string): Azure Blob Storage: Access Key
* `azure_blob_storage_sas_token` (string): Azure Blob Storage: Shared Access Signature (SAS) token
* `azure_files_storage_access_key` (string): Azure File Storage: Access Key
* `azure_files_storage_sas_token` (string): Azure File Storage: Shared Access Signature (SAS) token
* `backblaze_b2_application_key` (string): Backblaze B2 Cloud Storage: applicationKey
* `backblaze_b2_key_id` (string): Backblaze B2 Cloud Storage: keyID
* `cloudflare_secret_key` (string): Cloudflare: Secret Key
* `filebase_secret_key` (string): Filebase: Secret Key
* `google_cloud_storage_credentials_json` (string): Google Cloud Storage: JSON file that contains the private key. To generate see https://cloud.google.com/storage/docs/json_api/v1/how-tos/authorizing#APIKey
* `google_cloud_storage_s3_compatible_secret_key` (string): Google Cloud Storage: S3-compatible secret key
* `linode_secret_key` (string): Linode: Secret Key
* `s3_compatible_secret_key` (string): S3-compatible: Secret Key
* `wasabi_secret_key` (string): Wasabi: Secret Key
* `allow_relative_paths` (boolean): Allow relative paths in SFTP. If true, paths will not be forced to be absolute, allowing operations relative to the user's home directory.
* `aws_access_key` (string): AWS Access Key.
* `azure_blob_storage_account` (string): Azure Blob Storage: Account name. Changing this clears any saved credentials that are not provided with the change.
* `azure_blob_storage_container` (string): Azure Blob Storage: Container name
* `azure_blob_storage_dns_suffix` (string): Azure Blob Storage: Custom DNS suffix. Changing this clears any saved credentials that are not provided with the change.
* `azure_blob_storage_hierarchical_namespace` (boolean): Azure Blob Storage: Does the storage account has hierarchical namespace feature enabled?
* `azure_files_storage_account` (string): Azure Files: Storage Account name. Changing this clears any saved credentials that are not provided with the change.
* `azure_files_storage_dns_suffix` (string): Azure Files: Custom DNS suffix. Changing this clears any saved credentials that are not provided with the change.
* `azure_files_storage_share_name` (string): Azure Files:  Storage Share name
* `backblaze_b2_bucket` (string): Backblaze B2 Cloud Storage: Bucket name
* `backblaze_b2_s3_endpoint` (string): Backblaze B2 Cloud Storage: S3 Endpoint
* `buffer_uploads` (string): If set to always, uploads to this server will be uploaded first to Files.com before being sent to the remote server. This can improve performance in certain access patterns, such as high-latency connections.  It will cause data to be temporarily stored in Files.com. If set to auto, we will perform this optimization if we believe it to be a benefit in a given situation.
* `cloudflare_access_key` (string): Cloudflare: Access Key.
* `cloudflare_bucket` (string): Cloudflare: Bucket name
* `cloudflare_endpoint` (string): Cloudflare: endpoint. Changing this clears any saved credentials that are not provided with the change.
* `description` (string): Internal description for your reference
* `dropbox_teams` (boolean): Dropbox: If true, list Team folders in root?
* `enable_dedicated_ips` (boolean): `true` if remote server only accepts connections from dedicated IPs
* `filebase_access_key` (string): Filebase: Access Key.
* `filebase_bucket` (string): Filebase: Bucket name
* `files_api_key` (string): Files.com direct link: API key used once to pair the remote server.
* `files_agent_permission_set` (string): Agent file permissions: `read_only`, `write_only`, or `read_write`. Files.com writes this value as `permission_set` in the configuration file generated for this Remote Server. Setting it on Create or Update changes the generated file, not a running Agent. The Agent enforces the permissions in its local configuration file, controlled by the host's system administrator, and reports them at registration, replacing the stored value.
* `files_agent_root` (string): Agent local root path. Files.com writes this value as `root` in the configuration file generated for this Remote Server. Setting it on Create or Update changes the generated file, not a running Agent. The Agent enforces the root in its local configuration file, controlled by the host's system administrator, and reports it at registration, replacing the stored value.
* `files_agent_version` (string): Files.com Agent version reported by the Agent at each registration, replacing the stored value. This field is not included in the generated Agent configuration file. Setting it on Create or Update does not update the running Agent.
* `outbound_agent_id` (int64): Route traffic to outbound on a files-agent. Changing this clears any saved credentials that are not provided with the change. OAuth accounts must be reconnected after the change is saved.
* `custom_domain_id` (int64): Custom Domain ID whose dedicated IP addresses are selected when this Remote Server uses dedicated IPs. Must be available to this Remote Server's workspace. Requires enable_dedicated_ips and cannot be combined with an outbound Agent. Set to null to use the site's default dedicated IPs.
* `google_cloud_storage_authentication_method` (string): Google Cloud Storage: Authentication method. Can be json, hmac, or oauth.
* `google_cloud_storage_bucket` (string): Google Cloud Storage: Bucket Name
* `google_cloud_storage_oauth_scope` (string): Google Cloud Storage: OAuth scope. Can be https://www.googleapis.com/auth/devstorage.read_only or https://www.googleapis.com/auth/devstorage.read_write.
* `google_cloud_storage_project_id` (string): Google Cloud Storage: Project ID
* `google_cloud_storage_s3_compatible_access_key` (string): Google Cloud Storage: S3-compatible Access Key.
* `hostname` (string): Hostname or IP address. For Agent Remote Servers, the Agent reports the hostname it connects from at each registration, replacing the stored value. This field is not included in the generated Agent configuration file. Setting it on Create or Update does not change the running Agent. Except for Agent Remote Servers, changing this clears any saved credentials that are not provided with the change.
* `linode_access_key` (string): Linode: Access Key
* `linode_bucket` (string): Linode: Bucket name
* `linode_region` (string): Linode: region
* `max_connections` (int64): Max number of parallel connections.  Ignored for S3 connections (we will parallelize these as much as possible).
* `name` (string): Internal name for your reference
* `one_drive_account_type` (string): OneDrive: Either personal or business_other account types
* `pin_to_site_region` (boolean): If true, we will ensure that all communications with this remote server are made through the primary region of the site.  This setting can also be overridden by a site-wide setting which will force it to true.
* `port` (int64): Port for remote server. For Agent Remote Servers, the Agent reports its downstream proxy port at each registration, replacing the stored value. This field is not included in the generated Agent configuration file. Setting it on Create or Update does not change the running Agent.
* `upload_staging_path` (string): Upload staging path.  Applies to SFTP only.  If a path is provided here, files will first be uploaded to this path on the remote folder and the moved into the final correct path via an SFTP move command.  This is required by some remote MFT systems to emulate atomic uploads, which are otherwise not supoprted by SFTP.
* `remote_server_credential_id` (int64): ID of Remote Server Credential, if applicable. Except for Agent Remote Servers, changing where the Remote Server connects clears this unless it is provided with the change.
* `s3_assume_role_arn` (string): AWS IAM Role ARN for AssumeRole authentication.
* `s3_assume_role_duration_seconds` (int64): Session duration in seconds for AssumeRole authentication (900-43200).
* `s3_bucket` (string): S3 bucket name
* `s3_compatible_access_key` (string): S3-compatible: Access Key
* `s3_compatible_bucket` (string): S3-compatible: Bucket name
* `s3_compatible_endpoint` (string): S3-compatible: endpoint. Changing this clears any saved credentials that are not provided with the change.
* `s3_compatible_region` (string): S3-compatible: region
* `s3_compatible_virtual_hosted_style` (boolean): S3-compatible: If true, use virtual-hosted-style URLs instead of path-style URLs
* `s3_kms_key_id` (string): ARN of the AWS KMS key that encrypts files written to the bucket (SSE-KMS). Leave blank unless your bucket requires a specific key.
* `s3_region` (string): S3 region
* `server_certificate` (string): Remote server certificate
* `server_host_key` (string): Pinned SSH host key or OpenSSH host certificate for SFTP. If omitted, Files.com detects and stores a host key, preferring plain keys over certificates. With `server_certificate=require_match` (the default), the server must present the exact pinned key or certificate and prove it holds the matching private key. A pinned certificate is compared in full, so renewal can require updating `server_host_key` even when its underlying key is unchanged. Files.com does not check certificate CA signatures, principals, or validity periods. Certificate expiration alone does not end the pin. Update `server_host_key` to replace the pin.
* `server_type` (string): Remote server type.
* `site_admin_access` (boolean): Owner's preference for administrator access to this user-owned Remote Server. Null uses the Site policy's default. Only the owner may change it when the Site policy allows user choice.
* `sharepoint_client_id` (string): SharePoint: Microsoft Entra application client ID for app-only authentication.
* `sharepoint_site_url` (string): SharePoint: Site URL to scope app-only authentication to a single site. Leave blank to browse all sites.
* `sharepoint_tenant_id` (string): SharePoint: Microsoft Entra tenant ID for app-only authentication.
* `ssl` (string): Should we require SSL?
* `username` (string): Remote server username.
* `wasabi_access_key` (string): Wasabi: Access Key.
* `wasabi_bucket` (string): Wasabi: Bucket name
* `wasabi_region` (string): Wasabi: Region


---

## Delete Remote Server

```python
files_sdk.remote_server.delete(id)
```

### Parameters

* `id` (int64): Required - Remote Server ID.


---

## List Files.com Agent nodes

```python
remote_server = files_sdk.remote_server.find(id)
remote_server.agent_nodes()
```

### Parameters

* `id` (int64): Required - Remote Server ID.


---

## Push update to Files Agent

```python
remote_server = files_sdk.remote_server.find(id)
remote_server.agent_push_update()
```

### Parameters

* `id` (int64): Required - Remote Server ID.


---

## Update Remote Server

```python
remote_server = files_sdk.remote_server.find(id)
remote_server.update({
  "reset_authentication": False,
  "allow_relative_paths": True,
  "aws_access_key": "example",
  "azure_blob_storage_account": "storage-account-name",
  "azure_blob_storage_container": "container-name",
  "azure_blob_storage_dns_suffix": "usgovcloudapi.net",
  "azure_blob_storage_hierarchical_namespace": True,
  "azure_files_storage_account": "storage-account-name",
  "azure_files_storage_dns_suffix": "file.core.windows.net",
  "azure_files_storage_share_name": "share-name",
  "backblaze_b2_bucket": "my-bucket",
  "backblaze_b2_s3_endpoint": "s3.us-west-001.backblazeb2.com",
  "buffer_uploads": "example",
  "cloudflare_access_key": "example",
  "cloudflare_bucket": "my-bucket",
  "cloudflare_endpoint": "https://<ACCOUNT_ID>.r2.cloudflarestorage.com",
  "description": "More information or notes about my server",
  "dropbox_teams": True,
  "enable_dedicated_ips": True,
  "filebase_access_key": "example",
  "filebase_bucket": "my-bucket",
  "files_agent_permission_set": "read_write",
  "files_agent_root": "example",
  "files_agent_version": "example",
  "outbound_agent_id": 1,
  "custom_domain_id": 1,
  "google_cloud_storage_authentication_method": "json",
  "google_cloud_storage_bucket": "my-bucket",
  "google_cloud_storage_oauth_scope": "https://www.googleapis.com/auth/devstorage.read_only",
  "google_cloud_storage_project_id": "my-project",
  "google_cloud_storage_s3_compatible_access_key": "example",
  "hostname": "remote-server.com",
  "linode_access_key": "example",
  "linode_bucket": "my-bucket",
  "linode_region": "us-east-1",
  "max_connections": 1,
  "name": "My Remote server",
  "one_drive_account_type": "personal",
  "pin_to_site_region": True,
  "port": 1,
  "upload_staging_path": "/tmp/uploads",
  "remote_server_credential_id": 1,
  "s3_assume_role_arn": "example",
  "s3_assume_role_duration_seconds": 1,
  "s3_bucket": "my-bucket",
  "s3_compatible_access_key": "example",
  "s3_compatible_bucket": "my-bucket",
  "s3_compatible_endpoint": "mys3platform.com",
  "s3_compatible_region": "us-east-1",
  "s3_compatible_virtual_hosted_style": True,
  "s3_kms_key_id": "arn:aws:kms:us-east-1:111122223333:key/1234abcd-12ab-34cd-56ef-1234567890ab",
  "s3_region": "us-east-1",
  "server_certificate": "require_match",
  "server_host_key": "[public key]",
  "server_type": "s3",
  "site_admin_access": True,
  "sharepoint_client_id": "00000000-0000-0000-0000-000000000000",
  "sharepoint_site_url": "https://example.sharepoint.com/sites/accounting",
  "sharepoint_tenant_id": "00000000-0000-0000-0000-000000000000",
  "ssl": "if_available",
  "username": "user",
  "wasabi_access_key": "example",
  "wasabi_bucket": "my-bucket",
  "wasabi_region": "us-west-1"
})
```

### Parameters

* `id` (int64): Required - Remote Server ID.
* `password` (string): Password, if needed.
* `private_key` (string): Private key, if needed.
* `private_key_passphrase` (string): Passphrase for private key if needed.
* `reset_authentication` (boolean): Reset authenticated account?
* `sharepoint_client_certificate` (string): SharePoint: PEM-encoded certificate and unencrypted private key for app-only authentication.
* `sharepoint_client_secret` (string): SharePoint: Microsoft Entra application client secret for app-only authentication.
* `ssl_certificate` (string): SSL client certificate.
* `aws_secret_key` (string): AWS: secret key.
* `azure_blob_storage_access_key` (string): Azure Blob Storage: Access Key
* `azure_blob_storage_sas_token` (string): Azure Blob Storage: Shared Access Signature (SAS) token
* `azure_files_storage_access_key` (string): Azure File Storage: Access Key
* `azure_files_storage_sas_token` (string): Azure File Storage: Shared Access Signature (SAS) token
* `backblaze_b2_application_key` (string): Backblaze B2 Cloud Storage: applicationKey
* `backblaze_b2_key_id` (string): Backblaze B2 Cloud Storage: keyID
* `cloudflare_secret_key` (string): Cloudflare: Secret Key
* `filebase_secret_key` (string): Filebase: Secret Key
* `google_cloud_storage_credentials_json` (string): Google Cloud Storage: JSON file that contains the private key. To generate see https://cloud.google.com/storage/docs/json_api/v1/how-tos/authorizing#APIKey
* `google_cloud_storage_s3_compatible_secret_key` (string): Google Cloud Storage: S3-compatible secret key
* `linode_secret_key` (string): Linode: Secret Key
* `s3_compatible_secret_key` (string): S3-compatible: Secret Key
* `wasabi_secret_key` (string): Wasabi: Secret Key
* `allow_relative_paths` (boolean): Allow relative paths in SFTP. If true, paths will not be forced to be absolute, allowing operations relative to the user's home directory.
* `aws_access_key` (string): AWS Access Key.
* `azure_blob_storage_account` (string): Azure Blob Storage: Account name. Changing this clears any saved credentials that are not provided with the change.
* `azure_blob_storage_container` (string): Azure Blob Storage: Container name
* `azure_blob_storage_dns_suffix` (string): Azure Blob Storage: Custom DNS suffix. Changing this clears any saved credentials that are not provided with the change.
* `azure_blob_storage_hierarchical_namespace` (boolean): Azure Blob Storage: Does the storage account has hierarchical namespace feature enabled?
* `azure_files_storage_account` (string): Azure Files: Storage Account name. Changing this clears any saved credentials that are not provided with the change.
* `azure_files_storage_dns_suffix` (string): Azure Files: Custom DNS suffix. Changing this clears any saved credentials that are not provided with the change.
* `azure_files_storage_share_name` (string): Azure Files:  Storage Share name
* `backblaze_b2_bucket` (string): Backblaze B2 Cloud Storage: Bucket name
* `backblaze_b2_s3_endpoint` (string): Backblaze B2 Cloud Storage: S3 Endpoint
* `buffer_uploads` (string): If set to always, uploads to this server will be uploaded first to Files.com before being sent to the remote server. This can improve performance in certain access patterns, such as high-latency connections.  It will cause data to be temporarily stored in Files.com. If set to auto, we will perform this optimization if we believe it to be a benefit in a given situation.
* `cloudflare_access_key` (string): Cloudflare: Access Key.
* `cloudflare_bucket` (string): Cloudflare: Bucket name
* `cloudflare_endpoint` (string): Cloudflare: endpoint. Changing this clears any saved credentials that are not provided with the change.
* `description` (string): Internal description for your reference
* `dropbox_teams` (boolean): Dropbox: If true, list Team folders in root?
* `enable_dedicated_ips` (boolean): `true` if remote server only accepts connections from dedicated IPs
* `filebase_access_key` (string): Filebase: Access Key.
* `filebase_bucket` (string): Filebase: Bucket name
* `files_api_key` (string): Files.com direct link: API key used once to pair the remote server.
* `files_agent_permission_set` (string): Agent file permissions: `read_only`, `write_only`, or `read_write`. Files.com writes this value as `permission_set` in the configuration file generated for this Remote Server. Setting it on Create or Update changes the generated file, not a running Agent. The Agent enforces the permissions in its local configuration file, controlled by the host's system administrator, and reports them at registration, replacing the stored value.
* `files_agent_root` (string): Agent local root path. Files.com writes this value as `root` in the configuration file generated for this Remote Server. Setting it on Create or Update changes the generated file, not a running Agent. The Agent enforces the root in its local configuration file, controlled by the host's system administrator, and reports it at registration, replacing the stored value.
* `files_agent_version` (string): Files.com Agent version reported by the Agent at each registration, replacing the stored value. This field is not included in the generated Agent configuration file. Setting it on Create or Update does not update the running Agent.
* `outbound_agent_id` (int64): Route traffic to outbound on a files-agent. Changing this clears any saved credentials that are not provided with the change. OAuth accounts must be reconnected after the change is saved.
* `custom_domain_id` (int64): Custom Domain ID whose dedicated IP addresses are selected when this Remote Server uses dedicated IPs. Must be available to this Remote Server's workspace. Requires enable_dedicated_ips and cannot be combined with an outbound Agent. Set to null to use the site's default dedicated IPs.
* `google_cloud_storage_authentication_method` (string): Google Cloud Storage: Authentication method. Can be json, hmac, or oauth.
* `google_cloud_storage_bucket` (string): Google Cloud Storage: Bucket Name
* `google_cloud_storage_oauth_scope` (string): Google Cloud Storage: OAuth scope. Can be https://www.googleapis.com/auth/devstorage.read_only or https://www.googleapis.com/auth/devstorage.read_write.
* `google_cloud_storage_project_id` (string): Google Cloud Storage: Project ID
* `google_cloud_storage_s3_compatible_access_key` (string): Google Cloud Storage: S3-compatible Access Key.
* `hostname` (string): Hostname or IP address. For Agent Remote Servers, the Agent reports the hostname it connects from at each registration, replacing the stored value. This field is not included in the generated Agent configuration file. Setting it on Create or Update does not change the running Agent. Except for Agent Remote Servers, changing this clears any saved credentials that are not provided with the change.
* `linode_access_key` (string): Linode: Access Key
* `linode_bucket` (string): Linode: Bucket name
* `linode_region` (string): Linode: region
* `max_connections` (int64): Max number of parallel connections.  Ignored for S3 connections (we will parallelize these as much as possible).
* `name` (string): Internal name for your reference
* `one_drive_account_type` (string): OneDrive: Either personal or business_other account types
* `pin_to_site_region` (boolean): If true, we will ensure that all communications with this remote server are made through the primary region of the site.  This setting can also be overridden by a site-wide setting which will force it to true.
* `port` (int64): Port for remote server. For Agent Remote Servers, the Agent reports its downstream proxy port at each registration, replacing the stored value. This field is not included in the generated Agent configuration file. Setting it on Create or Update does not change the running Agent.
* `upload_staging_path` (string): Upload staging path.  Applies to SFTP only.  If a path is provided here, files will first be uploaded to this path on the remote folder and the moved into the final correct path via an SFTP move command.  This is required by some remote MFT systems to emulate atomic uploads, which are otherwise not supoprted by SFTP.
* `remote_server_credential_id` (int64): ID of Remote Server Credential, if applicable. Except for Agent Remote Servers, changing where the Remote Server connects clears this unless it is provided with the change.
* `s3_assume_role_arn` (string): AWS IAM Role ARN for AssumeRole authentication.
* `s3_assume_role_duration_seconds` (int64): Session duration in seconds for AssumeRole authentication (900-43200).
* `s3_bucket` (string): S3 bucket name
* `s3_compatible_access_key` (string): S3-compatible: Access Key
* `s3_compatible_bucket` (string): S3-compatible: Bucket name
* `s3_compatible_endpoint` (string): S3-compatible: endpoint. Changing this clears any saved credentials that are not provided with the change.
* `s3_compatible_region` (string): S3-compatible: region
* `s3_compatible_virtual_hosted_style` (boolean): S3-compatible: If true, use virtual-hosted-style URLs instead of path-style URLs
* `s3_kms_key_id` (string): ARN of the AWS KMS key that encrypts files written to the bucket (SSE-KMS). Leave blank unless your bucket requires a specific key.
* `s3_region` (string): S3 region
* `server_certificate` (string): Remote server certificate
* `server_host_key` (string): Pinned SSH host key or OpenSSH host certificate for SFTP. If omitted, Files.com detects and stores a host key, preferring plain keys over certificates. With `server_certificate=require_match` (the default), the server must present the exact pinned key or certificate and prove it holds the matching private key. A pinned certificate is compared in full, so renewal can require updating `server_host_key` even when its underlying key is unchanged. Files.com does not check certificate CA signatures, principals, or validity periods. Certificate expiration alone does not end the pin. Update `server_host_key` to replace the pin.
* `server_type` (string): Remote server type.
* `site_admin_access` (boolean): Owner's preference for administrator access to this user-owned Remote Server. Null uses the Site policy's default. Only the owner may change it when the Site policy allows user choice.
* `sharepoint_client_id` (string): SharePoint: Microsoft Entra application client ID for app-only authentication.
* `sharepoint_site_url` (string): SharePoint: Site URL to scope app-only authentication to a single site. Leave blank to browse all sites.
* `sharepoint_tenant_id` (string): SharePoint: Microsoft Entra tenant ID for app-only authentication.
* `ssl` (string): Should we require SSL?
* `username` (string): Remote server username.
* `wasabi_access_key` (string): Wasabi: Access Key.
* `wasabi_bucket` (string): Wasabi: Bucket name
* `wasabi_region` (string): Wasabi: Region


---

## Delete Remote Server

```python
remote_server = files_sdk.remote_server.find(id)
remote_server.delete()
```

### Parameters

* `id` (int64): Required - Remote Server ID.
