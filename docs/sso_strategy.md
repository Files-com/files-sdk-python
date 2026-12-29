# SsoStrategy

## Example SsoStrategy Object

The API sends each `SsoStrategy` record as JSON, such as:

```json
{
  "protocol": "oauth2",
  "provider": "okta",
  "label": "My Corporate SSO Provider",
  "logo_url": "https://mysite.files.com/.../logo.png",
  "id": 1,
  "enabled": true,
  "user_count": 1,
  "saml_provider_cert_fingerprint": "example",
  "saml_provider_issuer_url": "example",
  "saml_provider_metadata_content": "example",
  "saml_provider_metadata_url": "example",
  "saml_provider_slo_target_url": "example",
  "saml_provider_sso_target_url": "example",
  "scim_authentication_method": "example",
  "scim_username": "example",
  "scim_oauth_access_token": "example",
  "scim_oauth_access_token_expires_at": "example",
  "subdomain": "",
  "provision_users": false,
  "provision_groups": false,
  "deprovision_users": false,
  "deprovision_groups": false,
  "deprovision_behavior": "disable",
  "provision_group_default": "Employees",
  "provision_group_exclusion": "Employees",
  "provision_group_inclusion": "Employees",
  "provision_group_required": "example",
  "provision_email_signup_groups": "Employees",
  "provision_readonly_site_admin_groups": "Employees",
  "provision_site_admin_groups": "Employees",
  "provision_group_admin_groups": "Employees",
  "provision_attachments_permission": true,
  "provision_dav_permission": true,
  "provision_ftp_permission": true,
  "provision_sftp_permission": true,
  "provision_time_zone": "Eastern Time (US & Canada)",
  "provision_company": "ACME Corp.",
  "provision_require_2fa": "always_require",
  "provision_filesystem_layout": "integration_centric",
  "provider_identifier": "",
  "ldap_base_dn": "example",
  "ldap_domain": "mysite.com",
  "display_on_login_page": true,
  "public_sso_domain": "partner.example.com",
  "ldap_host": "ldap.site.com",
  "ldap_host_2": "ldap2.site.com",
  "ldap_host_3": "ldap3.site.com",
  "ldap_port": 1,
  "ldap_provisioning_enabled": true,
  "ldap_secure": true,
  "ldap_server_certificate": "require_match",
  "ldap_type": "active_directory",
  "ldap_username": "[ldap username]",
  "ldap_username_field": "sAMAccountName"
}
```

* `protocol` (string): SSO Protocol
* `provider` (string): Provider name
* `label` (string): Custom label for the SSO provider on the login page.
* `logo_url` (string): URL holding a custom logo for the SSO provider on the login page.
* `id` (int64): ID
* `enabled` (boolean): Is strategy enabled?  This may become automatically set to `false` after a high number and duration of failures.
* `user_count` (int64): Count of users with this SSO Strategy
* `saml_provider_cert_fingerprint` (string): Identity provider sha256 cert fingerprint if saml_provider_metadata_url is not available.
* `saml_provider_issuer_url` (string): Identity provider issuer url
* `saml_provider_metadata_content` (string): Custom identity provider metadata
* `saml_provider_metadata_url` (string): Metadata URL for the SAML identity provider
* `saml_provider_slo_target_url` (string): Identity provider SLO endpoint
* `saml_provider_sso_target_url` (string): Identity provider SSO endpoint if saml_provider_metadata_url is not available.
* `scim_authentication_method` (string): SCIM authentication type.
* `scim_username` (string): SCIM username.
* `scim_oauth_access_token` (string): SCIM OAuth Access Token. Only returned when the token is first issued or reset.
* `scim_oauth_access_token_expires_at` (string): SCIM OAuth Access Token Expiration Time.
* `subdomain` (string): Subdomain or domain name for your auth provider.   Example: `https://[subdomain].okta.com/`
* `provision_users` (boolean): Auto-provision users?
* `provision_groups` (boolean): Auto-provision group membership based on group memberships on the SSO side?
* `deprovision_users` (boolean): Auto-deprovision users?
* `deprovision_groups` (boolean): Auto-deprovision group membership based on group memberships on the SSO side?
* `deprovision_behavior` (string): Method used for deprovisioning users.
* `provision_group_default` (string): Comma-separated list of group names for groups to automatically add all auto-provisioned users to.
* `provision_group_exclusion` (string): Comma-separated list of group names for groups (with optional wildcards) that will be excluded from auto-provisioning.
* `provision_group_inclusion` (string): Comma-separated list of group names for groups (with optional wildcards) that will be auto-provisioned.
* `provision_group_required` (string): Comma or newline separated list of group names (with optional wildcards) to require membership for user provisioning.
* `provision_email_signup_groups` (string): Comma-separated list of group names whose members sign in with email_signup authentication instead of SSO. Applies when a directory sync adds a user to a listed group, or first includes a member who was added another way; adding a member any other way does not itself change how they sign in. A user who is no longer in any listed group returns to SSO.
* `provision_readonly_site_admin_groups` (string): Comma-separated list of group names used to grant or remove Read-Only Site Admin access for users on this SSO provider. A directory sync that adds a user to a listed group, or first includes a member who was added another way, grants this access. When this list is nonempty, a directory sync that changes a user's groups and leaves them in no listed group removes it, including access granted manually. Directory syncs include SCIM requests from any provider on the site, LDAP syncs, and sign-ins that set the user's groups from the identity provider. Membership changes made any other way, including through the web app, API, SDKs, or CLI, do not affect administrator access.
* `provision_site_admin_groups` (string): Comma-separated list of group names used to grant or remove Site Admin access for users on this SSO provider. A directory sync that adds a user to a listed group, or first includes a member who was added another way, grants this access. When this list is nonempty, a directory sync that changes a user's groups and leaves them in no listed group removes it, including access granted manually. Directory syncs include SCIM requests from any provider on the site, LDAP syncs, and sign-ins that set the user's groups from the identity provider. Membership changes made any other way, including through the web app, API, SDKs, or CLI, do not affect administrator access.
* `provision_group_admin_groups` (string): Comma-separated list of group names whose members become Group Admins of that group when a directory sync adds them, or first includes them after they were added another way.
* `provision_attachments_permission` (boolean): 
* `provision_dav_permission` (boolean): Auto-provisioned users get WebDAV permission?
* `provision_ftp_permission` (boolean): Auto-provisioned users get FTP permission?
* `provision_sftp_permission` (boolean): Auto-provisioned users get SFTP permission?
* `provision_time_zone` (string): Default time zone for auto provisioned users.
* `provision_company` (string): Default company for auto provisioned users.
* `provision_require_2fa` (string): 2FA required setting for auto provisioned users. `use_system_setting` uses the site-wide setting, including SSO exemptions. `always_require` and `never_require` override the site-wide setting when user-level overrides are allowed.
* `provision_filesystem_layout` (string): File System layout to use for auto provisioned users.
* `provider_identifier` (string): URL-friendly, unique identifier for Azure SAML configuration
* `ldap_base_dn` (string): Base DN for looking up users in LDAP server
* `ldap_domain` (string): Domain name that will be appended to LDAP usernames
* `display_on_login_page` (boolean): Should this strategy be displayed on the login page?
* `public_sso_domain` (string): Username domain that can publicly discover this SSO provider on this site. Set to null to turn off discovery.
* `ldap_host` (string): LDAP host. Changing this to a new host clears the saved LDAP password unless ldap_password is provided with the change.
* `ldap_host_2` (string): LDAP backup host. Changing this to a new host clears the saved LDAP password unless ldap_password is provided with the change.
* `ldap_host_3` (string): LDAP backup host. Changing this to a new host clears the saved LDAP password unless ldap_password is provided with the change.
* `ldap_port` (int64): LDAP port. Changing this clears the saved LDAP password unless ldap_password is provided with the change.
* `ldap_provisioning_enabled` (boolean): Use LDAP server settings for scheduled provisioning while using this SSO provider for authentication?
* `ldap_secure` (boolean): Use secure LDAP?
* `ldap_server_certificate` (string): How to validate the LDAP server certificate. `require_match` validates the certificate chain and hostname; `allow_any` disables certificate validation.
* `ldap_type` (string): LDAP server type
* `ldap_username` (string): Username for signing in to LDAP server.
* `ldap_username_field` (string): LDAP username field

The functions below use the module's settings. Each is also a method of a client's
`client.sso_strategy` resource, such as
`client.sso_strategy.list(...)`,
which uses that client's configuration instead.


---

## List SSO Strategies

```python
files_sdk.sso_strategy.list()
```

### Parameters

* `cursor` (string): Used for pagination.  When a list request has more records available, cursors are provided in the response headers `X-Files-Cursor-Next` and `X-Files-Cursor-Prev`.  Send one of those cursor value here to resume an existing list from the next available record.  Note: many of our SDKs have iterator methods that will automatically handle cursor-based pagination.
* `per_page` (int64): Number of records to show per page.  (Max: 10000, 1,000 or less is recommended).
* `sort_by` (object): If set, sort records by the specified field in either `asc` or `desc` direction. Valid fields are .


---

## Show SSO Strategy

```python
files_sdk.sso_strategy.find(id)
```

### Parameters

* `id` (int64): Required - Sso Strategy ID.


---

## Synchronize provisioning data with the SSO remote server

```python
files_sdk.sso_strategy.sync(id)
```

### Parameters

* `id` (int64): Required - Sso Strategy ID.


---

## Synchronize provisioning data with the SSO remote server

```python
sso_strategy = files_sdk.sso_strategy.find(id)
sso_strategy.sync()
```

### Parameters

* `id` (int64): Required - Sso Strategy ID.
