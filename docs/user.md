# User

## Example User Object

The API sends each `User` record as JSON, such as:

```json
{
  "id": 1,
  "username": "user",
  "admin_group_ids": [
    1
  ],
  "allowed_ips": "10.0.0.0/8\n127.0.0.1",
  "attachments_permission": true,
  "api_keys_count": 1,
  "authenticate_until": "2000-01-01T01:00:00Z",
  "authentication_method": "password",
  "avatar_url": "example",
  "billable": true,
  "billing_permission": false,
  "bypass_site_allowed_ips": false,
  "bypass_user_lifecycle_rules": false,
  "created_at": "2000-01-01T01:00:00Z",
  "dav_permission": true,
  "disabled": true,
  "disabled_expired_or_inactive": true,
  "ai_assistant_personality_id": 1,
  "desktop_configuration_profile_id": 1,
  "integration_centric_profile_id": 1,
  "email": "john.doe@files.com",
  "filesystem_layout": "site_root",
  "first_login_at": "2000-01-01T01:00:00Z",
  "ftp_permission": true,
  "group_ids": "example",
  "header_text": "User-specific message.",
  "language": "en",
  "last_login_at": "2000-01-01T01:00:00Z",
  "last_web_login_at": "2000-01-01T01:00:00Z",
  "last_ftp_login_at": "2000-01-01T01:00:00Z",
  "last_sftp_login_at": "2000-01-01T01:00:00Z",
  "last_dav_login_at": "2000-01-01T01:00:00Z",
  "last_desktop_login_at": "2000-01-01T01:00:00Z",
  "last_restapi_login_at": "2000-01-01T01:00:00Z",
  "last_api_use_at": "2000-01-01T01:00:00Z",
  "last_active_at": "2000-01-01T01:00:00Z",
  "last_protocol_cipher": "example",
  "lockout_expires": "2000-01-01T01:00:00Z",
  "name": "John Doe",
  "company": "ACME Corp.",
  "notes": "Internal notes on this user.",
  "notification_daily_send_time": 18,
  "office_integration_enabled": true,
  "partner_admin": true,
  "partner_id": 1,
  "partner_name": "example",
  "password_set_at": "2000-01-01T01:00:00Z",
  "password_validity_days": 1,
  "primary_group_id": 1,
  "public_keys_count": 1,
  "receive_admin_alerts": true,
  "notify_on_all_site_warnings": true,
  "notify_on_all_sso_failures": true,
  "notify_on_all_user_security_events": true,
  "notify_on_all_pending_work_failures": true,
  "notify_on_all_siem_http_destination_failures": true,
  "notify_on_all_sync_failures": true,
  "notify_on_all_automation_failures": true,
  "notify_on_all_expectation_failures": true,
  "require_2fa": "always_require",
  "require_login_by": "2000-01-01T01:00:00Z",
  "active_2fa": true,
  "require_password_change": true,
  "password_expired": true,
  "responsible_group_id": 1,
  "responsible_user_id": 1,
  "readonly_site_admin": true,
  "restapi_permission": true,
  "s3_compatible_endpoint_permission": true,
  "self_managed": true,
  "sftp_permission": true,
  "site_admin": true,
  "workspace_admin": true,
  "site_id": 1,
  "workspace_id": 1,
  "preferred_workspace_id": 1,
  "skip_welcome_screen": true,
  "ftp_tls_session_reuse_required": "use_system_setting",
  "ssl_required": "always_require",
  "sso_strategy_id": 1,
  "externally_managed": true,
  "tags": "example",
  "time_zone": "Pacific Time (US & Canada)",
  "type_of_2fa": "yubi",
  "type_of_2fa_for_display": "yubi",
  "user_root": "example",
  "user_home": "example",
  "days_remaining_until_password_expire": 1,
  "password_expire_at": "2000-01-01T01:00:00Z"
}
```

* `id` (int64): User ID
* `username` (string): User's username
* `admin_group_ids` (array(int64)): List of group IDs of which this user is an administrator
* `allowed_ips` (string): A list of allowed IPs if applicable.  Newline delimited
* `attachments_permission` (boolean): If `true`, the user can user create Bundles (aka Share Links). Use the bundle permission instead.
* `api_keys_count` (int64): Number of API keys associated with this user
* `authenticate_until` (date-time): Scheduled Date/Time at which user will be deactivated
* `authentication_method` (string): How is this user authenticated?
* `avatar_url` (string): URL holding the user's avatar
* `billable` (boolean): Is this a billable user record?
* `billing_permission` (boolean): Allow this user to perform operations on the account, payments, and invoices?
* `bypass_site_allowed_ips` (boolean): Allow this user to skip site-wide IP blacklists?
* `bypass_user_lifecycle_rules` (boolean): Exempt this user from user lifecycle rules?
* `created_at` (date-time): When this user was created
* `dav_permission` (boolean): Can the user connect with WebDAV?
* `disabled` (boolean): Is user disabled? Disabled users cannot log in, and do not count for billing purposes. Users can be automatically disabled after an inactivity period via a Site setting or schedule to be deactivated after specific date.
* `disabled_expired_or_inactive` (boolean): Computed property that returns true if user disabled or expired or inactive.
* `ai_assistant_personality_id` (int64): AI Assistant Personality ID assigned directly to this user, if any.
* `desktop_configuration_profile_id` (int64): Desktop Configuration Profile ID assigned directly to this user, if any.
* `integration_centric_profile_id` (int64): Integration Centric Profile ID assigned directly to this user, if any.
* `email` (email): User email address
* `filesystem_layout` (string): File system layout
* `first_login_at` (date-time): User's first login time
* `ftp_permission` (boolean): Can the user access with FTP/FTPS?
* `group_ids` (string): Comma-separated list of group IDs of which this user is a member
* `header_text` (string): Text to display to the user in the header of the UI
* `language` (string): Preferred language
* `last_login_at` (date-time): User's most recent login time via any protocol
* `last_web_login_at` (date-time): User's most recent login time via web
* `last_ftp_login_at` (date-time): User's most recent login time via FTP
* `last_sftp_login_at` (date-time): User's most recent login time via SFTP
* `last_dav_login_at` (date-time): User's most recent login time via WebDAV
* `last_desktop_login_at` (date-time): User's most recent login time via Desktop app
* `last_restapi_login_at` (date-time): User's most recent login time via Rest API
* `last_api_use_at` (date-time): User's most recent API use time
* `last_active_at` (date-time): User's most recent activity time, which is the latest of most recent login, most recent API use, enablement, or creation
* `last_protocol_cipher` (string): The most recent protocol and cipher used
* `lockout_expires` (date-time): Time in the future that the user will no longer be locked out if applicable
* `name` (string): User's full name
* `company` (string): User's company
* `notes` (string): Any internal notes on the user
* `notification_daily_send_time` (int64): Hour of the day at which daily notifications should be sent. Can be in range 0 to 23
* `office_integration_enabled` (boolean): Enable integration with Office for the web?
* `partner_admin` (boolean): Is this user a Partner administrator?
* `partner_id` (int64): Partner ID if this user belongs to a Partner
* `partner_name` (string): Name of the Partner if this user belongs to a Partner
* `password_set_at` (date-time): Last time the user's password was set
* `password_validity_days` (int64): Number of days to allow user to use the same password
* `primary_group_id` (int64): Primary group ID for Group Admin scoping
* `public_keys_count` (int64): Number of public keys associated with this user
* `receive_admin_alerts` (boolean): Deprecated. Use notify_on_all_site_warnings and granular failure notification preferences instead.
* `notify_on_all_site_warnings` (boolean): Should the user receive site warnings via email?
* `notify_on_all_sso_failures` (boolean): Should the user receive sso/scim/ldap configuration/sync failures via email?
* `notify_on_all_user_security_events` (boolean): Should the user receive user security events via email?
* `notify_on_all_pending_work_failures` (boolean): Should the user receive pending work failures via email?
* `notify_on_all_siem_http_destination_failures` (boolean): Should the user receive siem failures via email?
* `notify_on_all_sync_failures` (boolean): Should the user receive sync failures via email?
* `notify_on_all_automation_failures` (boolean): Should the user receive automation failures via email?
* `notify_on_all_expectation_failures` (boolean): Should the user receive expectation failures and misses via email?
* `require_2fa` (string): 2FA required setting. `use_system_setting` uses the site-wide setting, including SSO exemptions. `always_require` and `never_require` override the site-wide setting when user-level overrides are allowed.
* `require_login_by` (date-time): Require user to login by specified date otherwise it will be disabled.
* `active_2fa` (boolean): Is 2fa active for the user?
* `require_password_change` (boolean): Is a password change required upon next user login?
* `password_expired` (boolean): Is user's password expired?
* `responsible_group_id` (int64): ID of the internal Group responsible for this Partner User, overriding the Partner default.
* `responsible_user_id` (int64): ID of the internal User responsible for this Partner User, overriding the Partner default.
* `readonly_site_admin` (boolean): Is the user an allowed to view all (non-billing) site configuration for this site?
* `restapi_permission` (boolean): Can this user access the Web app, Desktop app, SDKs, or REST API?  (All of these tools use the API internally, so this is one unified permission set.)
* `s3_compatible_endpoint_permission` (boolean): Can the user access the S3-compatible endpoint? Defaults to true.
* `self_managed` (boolean): Does this user manage it's own credentials or is it a shared/bot user?
* `sftp_permission` (boolean): Can the user access with SFTP?
* `site_admin` (boolean): Is the user an administrator for this site?
* `workspace_admin` (boolean): Whether the user is an administrator of their own Custom Workspace. Does not reflect administration granted through Permissions.
* `site_id` (int64): Site ID
* `workspace_id` (int64): ID of the Workspace the user belongs to. 0 is the Default Workspace.
* `preferred_workspace_id` (int64): Workspace ID the user should land in by default when more than one Workspace is available.
* `skip_welcome_screen` (boolean): Skip Welcome page in the UI?
* `ftp_tls_session_reuse_required` (string): FTP TLS session reuse requirement: use_system_setting, always_require, or never_require
* `ssl_required` (string): SSL required setting
* `sso_strategy_id` (int64): SSO (Single Sign On) strategy ID for the user, if applicable.
* `externally_managed` (boolean): Is this user managed by a SsoStrategy?
* `tags` (string): Comma-separated list of Tags for this user. Tags are used for other features, such as UserLifecycleRules, which can target specific tags.  Tags must only contain lowercase letters, numbers, and hyphens.
* `time_zone` (string): User time zone
* `type_of_2fa` (string): Type(s) of 2FA methods in use, for programmatic use.  Will be either `sms`, `totp`, `webauthn`, `yubi`, `email`, or multiple values sorted alphabetically and joined by an underscore.  Does not specify whether user has more than one of a given method.
* `type_of_2fa_for_display` (string): Type(s) of 2FA methods in use, formatted for displaying in the UI.  Unlike `type_of_2fa`, this value will make clear when a user has more than 1 of the same type of method.
* `user_root` (string): If filesystem layout is user_root, this path is the root path the user is fixed to for all interfaces. If the filesystem layout is site_root or partner_root, this acts as a root folder only for FTP and SFTP (SFTP applicability also requires a site-wide setting to be set). For partner_root layout, this path is relative to the Partner root folder for all callers and blank opts out of an additional protocol root. In this situation, this path is not applied to the API, Desktop, or Web interface.
* `user_home` (string): Home folder for FTP/SFTP. For users with the partner_root filesystem layout, this path is relative to the Partner root folder. In all other cases, it is an absolute path. Only applies to FTP and SFTP, and not any other interface.
* `days_remaining_until_password_expire` (int64): Number of days remaining until password expires
* `password_expire_at` (date-time): Password expiration datetime
* `avatar_file` (file): An image file for your user avatar.
* `avatar_delete` (boolean): If true, the avatar will be deleted.
* `change_password` (string): Used for changing a password on an existing user.
* `change_password_confirmation` (string): Optional, but if provided, we will ensure that it matches the value sent in `change_password`.
* `grant_permission` (string): Permission to grant on the User Root upon creation, or on the Workspace root when the User Root is blank. For the Default Workspace, a blank User Root uses the site root. `admin` on a Custom Workspace's root grants Workspace Administrator access; on a subfolder it grants Folder Admin access. Can be blank or `admin`, `full`, `read`, `write`, `list`, `read+write`, `list+write`, or `history`.
* `group_id` (int64): Group ID to associate this user with.
* `imported_password_hash` (string): Pre-calculated hash of the user's password. If supplied, this will be used to authenticate the user on first login. Supported hash methods are MD5, SHA1, and SHA256.
* `password` (string): User password.
* `password_confirmation` (string): Optional, but if provided, we will ensure that it matches the value sent in `password`.
* `announcements_read` (boolean): Signifies that the user has read all the announcements in the UI.
* `clear_2fa` (boolean): If true when changing authentication_method from `password` to `sso`, remove all two-factor methods; ignored in all other cases. Whenever this is true and the user has a two-factor method whose setup is complete, the request requires re-authentication.
* `convert_to_partner_user` (boolean): Required when assigning a Partner to an existing non-Partner user. If true, convert the user by assigning the partner_id provided.

The functions below use the module's settings. Each is also a method of a client's
`client.user` resource, such as
`client.user.list(...)`,
which uses that client's configuration instead.


---

## List Users

```python
files_sdk.user.list({
  "include_parent_site_users": False,
  "include_default_workspace_users": False
})
```

### Parameters

* `cursor` (string): Used for pagination.  When a list request has more records available, cursors are provided in the response headers `X-Files-Cursor-Next` and `X-Files-Cursor-Prev`.  Send one of those cursor value here to resume an existing list from the next available record.  Note: many of our SDKs have iterator methods that will automatically handle cursor-based pagination.
* `per_page` (int64): Number of records to show per page.  (Max: 10000, 1,000 or less is recommended).
* `sort_by` (object): If set, sort records by the specified field in either `asc` or `desc` direction. Valid fields are `site_id`, `company`, `name`, `email`, `username`, `workspace_id`, `last_desktop_login_at`, `authenticate_until`, `last_login_at`, `site_admin`, `disabled`, `password_validity_days`, `ssl_required` or `ftp_tls_session_reuse_required`.
* `filter` (object): If set, return records where the specified field is equal to the supplied value. Valid fields are `username`, `name`, `email`, `company`, `site_admin`, `password_validity_days`, `ssl_required`, `ftp_tls_session_reuse_required`, `last_login_at`, `authenticate_until`, `not_site_admin`, `disabled`, `partner_id`, `primary_group_id` or `workspace_id`. Valid field combinations are `[ site_admin, username ]`, `[ not_site_admin, username ]`, `[ workspace_id, username ]`, `[ company, name ]`, `[ workspace_id, name ]`, `[ workspace_id, email ]`, `[ workspace_id, company ]`, `[ workspace_id, site_admin ]`, `[ workspace_id, not_site_admin ]`, `[ workspace_id, disabled ]`, `[ workspace_id, partner_id ]`, `[ workspace_id, site_admin, username ]`, `[ workspace_id, not_site_admin, username ]`, `[ workspace_id, disabled, username ]`, `[ workspace_id, partner_id, username ]` or `[ workspace_id, company, name ]`.
* `filter_gt` (object): If set, return records where the specified field is greater than the supplied value. Valid fields are `password_validity_days`, `last_login_at` or `authenticate_until`.
* `filter_gteq` (object): If set, return records where the specified field is greater than or equal the supplied value. Valid fields are `password_validity_days`, `last_login_at` or `authenticate_until`.
* `filter_prefix` (object): If set, return records where the specified field is prefixed by the supplied value. Valid fields are `username`, `name`, `email` or `company`. Valid field combinations are `[ company, name ]`.
* `filter_lt` (object): If set, return records where the specified field is less than the supplied value. Valid fields are `password_validity_days`, `last_login_at` or `authenticate_until`.
* `filter_lteq` (object): If set, return records where the specified field is less than or equal the supplied value. Valid fields are `password_validity_days`, `last_login_at` or `authenticate_until`.
* `ids` (string): comma-separated list of User IDs
* `include_parent_site_users` (boolean): Include users from the parent site.
* `include_default_workspace_users` (boolean): When scoped to a Custom Workspace, include Default Workspace users who have permissions in that Workspace. Available to Site Administrators, and to Workspace Administrators and Folder Admins in that Workspace when the site shares its Default Workspace directory with Workspaces.
* `search` (string): Searches for partial matches of name, username, or email.


---

## Show User

```python
files_sdk.user.find(id)
```

### Parameters

* `id` (int64): Required - User ID.


---

## Create User

```python
files_sdk.user.create({
  "avatar_delete": False,
  "email": "john.doe@files.com",
  "group_id": 1,
  "group_ids": "example",
  "announcements_read": False,
  "ai_assistant_personality_id": 1,
  "allowed_ips": "10.0.0.0/8\n127.0.0.1",
  "attachments_permission": True,
  "authenticate_until": "2000-01-01T01:00:00Z",
  "authentication_method": "password",
  "billing_permission": False,
  "bypass_user_lifecycle_rules": False,
  "bypass_site_allowed_ips": False,
  "dav_permission": True,
  "desktop_configuration_profile_id": 1,
  "preferred_workspace_id": 1,
  "disabled": True,
  "filesystem_layout": "site_root",
  "ftp_permission": True,
  "header_text": "User-specific message.",
  "integration_centric_profile_id": 1,
  "language": "en",
  "notification_daily_send_time": 18,
  "name": "John Doe",
  "company": "ACME Corp.",
  "notes": "Internal notes on this user.",
  "office_integration_enabled": True,
  "partner_admin": True,
  "partner_id": 1,
  "password_validity_days": 1,
  "primary_group_id": 1,
  "readonly_site_admin": True,
  "receive_admin_alerts": True,
  "notify_on_all_site_warnings": True,
  "notify_on_all_sso_failures": True,
  "notify_on_all_user_security_events": True,
  "notify_on_all_pending_work_failures": True,
  "notify_on_all_siem_http_destination_failures": True,
  "notify_on_all_sync_failures": True,
  "notify_on_all_automation_failures": True,
  "notify_on_all_expectation_failures": True,
  "require_login_by": "2000-01-01T01:00:00Z",
  "require_password_change": True,
  "responsible_group_id": 1,
  "responsible_user_id": 1,
  "restapi_permission": True,
  "s3_compatible_endpoint_permission": True,
  "self_managed": True,
  "sftp_permission": True,
  "site_admin": True,
  "skip_welcome_screen": True,
  "ssl_required": "always_require",
  "ftp_tls_session_reuse_required": "use_system_setting",
  "sso_strategy_id": 1,
  "require_2fa": "always_require",
  "tags": "example",
  "time_zone": "Pacific Time (US & Canada)",
  "user_root": "example",
  "user_home": "example",
  "workspace_admin": True,
  "username": "user",
  "workspace_id": 1
})
```

### Parameters

* `avatar_file` (file): An image file for your user avatar. Pass bytes, a binary stream, a `files_sdk.Attachment` or a JSON file object. See [File Attachments](../README.md#file-attachments).
* `avatar_delete` (boolean): If true, the avatar will be deleted.
* `change_password` (string): Used for changing a password on an existing user.
* `change_password_confirmation` (string): Optional, but if provided, we will ensure that it matches the value sent in `change_password`.
* `email` (string): User's email.
* `grant_permission` (string): Permission to grant on the User Root upon creation, or on the Workspace root when the User Root is blank. For the Default Workspace, a blank User Root uses the site root. `admin` on a Custom Workspace's root grants Workspace Administrator access; on a subfolder it grants Folder Admin access. Can be blank or `admin`, `full`, `read`, `write`, `list`, `read+write`, `list+write`, or `history`.
* `group_id` (int64): Group ID to associate this user with.
* `group_ids` (string): A list of group ids to associate this user with.  Comma delimited.
* `imported_password_hash` (string): Pre-calculated hash of the user's password. If supplied, this will be used to authenticate the user on first login. Supported hash methods are MD5, SHA1, and SHA256.
* `password` (string): User password.
* `password_confirmation` (string): Optional, but if provided, we will ensure that it matches the value sent in `password`.
* `announcements_read` (boolean): Signifies that the user has read all the announcements in the UI.
* `ai_assistant_personality_id` (int64): AI Assistant Personality ID assigned directly to this user, if any.
* `allowed_ips` (string): A list of allowed IPs if applicable.  Newline delimited
* `attachments_permission` (boolean): DEPRECATED: If `true`, the user can user create Bundles (aka Share Links). Use the bundle permission instead.
* `authenticate_until` (string): Scheduled Date/Time at which user will be deactivated
* `authentication_method` (string): How is this user authenticated?
* `billing_permission` (boolean): Allow this user to perform operations on the account, payments, and invoices?
* `bypass_user_lifecycle_rules` (boolean): Exempt this user from user lifecycle rules?
* `bypass_site_allowed_ips` (boolean): Allow this user to skip site-wide IP blacklists?
* `dav_permission` (boolean): Can the user connect with WebDAV?
* `desktop_configuration_profile_id` (int64): Desktop Configuration Profile ID assigned directly to this user, if any.
* `preferred_workspace_id` (int64): Workspace ID the user should land in by default when more than one Workspace is available.
* `disabled` (boolean): Is user disabled? Disabled users cannot log in, and do not count for billing purposes. Users can be automatically disabled after an inactivity period via a Site setting or schedule to be deactivated after specific date.
* `filesystem_layout` (string): File system layout
* `ftp_permission` (boolean): Can the user access with FTP/FTPS?
* `header_text` (string): Text to display to the user in the header of the UI
* `integration_centric_profile_id` (int64): Integration Centric Profile ID assigned directly to this user, if any.
* `language` (string): Preferred language
* `notification_daily_send_time` (int64): Hour of the day at which daily notifications should be sent. Can be in range 0 to 23
* `name` (string): User's full name
* `company` (string): User's company
* `notes` (string): Any internal notes on the user
* `office_integration_enabled` (boolean): Enable integration with Office for the web?
* `partner_admin` (boolean): Is this user a Partner administrator?
* `partner_id` (int64): Partner ID if this user belongs to a Partner
* `password_validity_days` (int64): Number of days to allow user to use the same password
* `primary_group_id` (int64): Primary group ID for Group Admin scoping
* `readonly_site_admin` (boolean): Is the user an allowed to view all (non-billing) site configuration for this site?
* `receive_admin_alerts` (boolean): Deprecated. Use notify_on_all_site_warnings and granular failure notification preferences instead.
* `notify_on_all_site_warnings` (boolean): Should the user receive site warnings via email?
* `notify_on_all_sso_failures` (boolean): Should the user receive sso/scim/ldap configuration/sync failures via email?
* `notify_on_all_user_security_events` (boolean): Should the user receive user security events via email?
* `notify_on_all_pending_work_failures` (boolean): Should the user receive pending work failures via email?
* `notify_on_all_siem_http_destination_failures` (boolean): Should the user receive siem failures via email?
* `notify_on_all_sync_failures` (boolean): Should the user receive sync failures via email?
* `notify_on_all_automation_failures` (boolean): Should the user receive automation failures via email?
* `notify_on_all_expectation_failures` (boolean): Should the user receive expectation failures and misses via email?
* `require_login_by` (string): Require user to login by specified date otherwise it will be disabled.
* `require_password_change` (boolean): Is a password change required upon next user login?
* `responsible_group_id` (int64): ID of the internal Group responsible for this Partner User, overriding the Partner default.
* `responsible_user_id` (int64): ID of the internal User responsible for this Partner User, overriding the Partner default.
* `restapi_permission` (boolean): Can this user access the Web app, Desktop app, SDKs, or REST API?  (All of these tools use the API internally, so this is one unified permission set.)
* `s3_compatible_endpoint_permission` (boolean): Can the user access the S3-compatible endpoint? Defaults to true.
* `self_managed` (boolean): Does this user manage it's own credentials or is it a shared/bot user?
* `sftp_permission` (boolean): Can the user access with SFTP?
* `site_admin` (boolean): Is the user an administrator for this site?
* `skip_welcome_screen` (boolean): Skip Welcome page in the UI?
* `ssl_required` (string): SSL required setting
* `ftp_tls_session_reuse_required` (string): FTP TLS session reuse requirement: use_system_setting, always_require, or never_require
* `sso_strategy_id` (int64): SSO (Single Sign On) strategy ID for the user, if applicable.
* `require_2fa` (string): 2FA required setting. `use_system_setting` uses the site-wide setting, including SSO exemptions. `always_require` and `never_require` override the site-wide setting when user-level overrides are allowed.
* `tags` (string): Comma-separated list of Tags for this user. Tags are used for other features, such as UserLifecycleRules, which can target specific tags.  Tags must only contain lowercase letters, numbers, and hyphens.
* `time_zone` (string): User time zone
* `user_root` (string): If filesystem layout is user_root, this path is the root path the user is fixed to for all interfaces. If the filesystem layout is site_root or partner_root, this acts as a root folder only for FTP and SFTP (SFTP applicability also requires a site-wide setting to be set). For partner_root layout, this path is relative to the Partner root folder for all callers and blank opts out of an additional protocol root. In this situation, this path is not applied to the API, Desktop, or Web interface.
* `user_home` (string): Home folder for FTP/SFTP. For users with the partner_root filesystem layout, this path is relative to the Partner root folder. In all other cases, it is an absolute path. Only applies to FTP and SFTP, and not any other interface.
* `workspace_admin` (boolean): Whether the user is an administrator of their own Custom Workspace. Does not reflect administration granted through Permissions.
* `username` (string): Required - User's username
* `workspace_id` (int64): ID of the Workspace the user belongs to. 0 is the Default Workspace.


---

## Trigger 2FA Reset process for user who has lost access to their existing 2FA methods

```python
files_sdk.user.user_2fa_reset(id)
```

### Parameters

* `id` (int64): Required - User ID.


---

## Resend user welcome email

```python
files_sdk.user.resend_welcome_email(id)
```

### Parameters

* `id` (int64): Required - User ID.


---

## Unlock user who has been locked out due to failed logins

```python
files_sdk.user.unlock(id)
```

### Parameters

* `id` (int64): Required - User ID.


---

## Update User

```python
files_sdk.user.update(id, {
  "avatar_delete": False,
  "email": "john.doe@files.com",
  "group_id": 1,
  "group_ids": "example",
  "announcements_read": False,
  "ai_assistant_personality_id": 1,
  "allowed_ips": "10.0.0.0/8\n127.0.0.1",
  "attachments_permission": True,
  "authenticate_until": "2000-01-01T01:00:00Z",
  "authentication_method": "password",
  "billing_permission": False,
  "bypass_user_lifecycle_rules": False,
  "bypass_site_allowed_ips": False,
  "dav_permission": True,
  "desktop_configuration_profile_id": 1,
  "preferred_workspace_id": 1,
  "disabled": True,
  "filesystem_layout": "site_root",
  "ftp_permission": True,
  "header_text": "User-specific message.",
  "integration_centric_profile_id": 1,
  "language": "en",
  "notification_daily_send_time": 18,
  "name": "John Doe",
  "company": "ACME Corp.",
  "notes": "Internal notes on this user.",
  "office_integration_enabled": True,
  "partner_admin": True,
  "partner_id": 1,
  "password_validity_days": 1,
  "primary_group_id": 1,
  "readonly_site_admin": True,
  "receive_admin_alerts": True,
  "notify_on_all_site_warnings": True,
  "notify_on_all_sso_failures": True,
  "notify_on_all_user_security_events": True,
  "notify_on_all_pending_work_failures": True,
  "notify_on_all_siem_http_destination_failures": True,
  "notify_on_all_sync_failures": True,
  "notify_on_all_automation_failures": True,
  "notify_on_all_expectation_failures": True,
  "require_login_by": "2000-01-01T01:00:00Z",
  "require_password_change": True,
  "responsible_group_id": 1,
  "responsible_user_id": 1,
  "restapi_permission": True,
  "s3_compatible_endpoint_permission": True,
  "self_managed": True,
  "sftp_permission": True,
  "site_admin": True,
  "skip_welcome_screen": True,
  "ssl_required": "always_require",
  "ftp_tls_session_reuse_required": "use_system_setting",
  "sso_strategy_id": 1,
  "require_2fa": "always_require",
  "tags": "example",
  "time_zone": "Pacific Time (US & Canada)",
  "user_root": "example",
  "user_home": "example",
  "workspace_admin": True,
  "username": "user",
  "workspace_id": 1,
  "clear_2fa": False,
  "convert_to_partner_user": False
})
```

### Parameters

* `id` (int64): Required - User ID.
* `avatar_file` (file): An image file for your user avatar. Pass bytes, a binary stream, a `files_sdk.Attachment` or a JSON file object. See [File Attachments](../README.md#file-attachments).
* `avatar_delete` (boolean): If true, the avatar will be deleted.
* `change_password` (string): Used for changing a password on an existing user.
* `change_password_confirmation` (string): Optional, but if provided, we will ensure that it matches the value sent in `change_password`.
* `email` (string): User's email.
* `grant_permission` (string): Permission to grant on the User Root upon creation, or on the Workspace root when the User Root is blank. For the Default Workspace, a blank User Root uses the site root. `admin` on a Custom Workspace's root grants Workspace Administrator access; on a subfolder it grants Folder Admin access. Can be blank or `admin`, `full`, `read`, `write`, `list`, `read+write`, `list+write`, or `history`.
* `group_id` (int64): Group ID to associate this user with.
* `group_ids` (string): A list of group ids to associate this user with.  Comma delimited.
* `imported_password_hash` (string): Pre-calculated hash of the user's password. If supplied, this will be used to authenticate the user on first login. Supported hash methods are MD5, SHA1, and SHA256.
* `password` (string): User password.
* `password_confirmation` (string): Optional, but if provided, we will ensure that it matches the value sent in `password`.
* `announcements_read` (boolean): Signifies that the user has read all the announcements in the UI.
* `ai_assistant_personality_id` (int64): AI Assistant Personality ID assigned directly to this user, if any.
* `allowed_ips` (string): A list of allowed IPs if applicable.  Newline delimited
* `attachments_permission` (boolean): DEPRECATED: If `true`, the user can user create Bundles (aka Share Links). Use the bundle permission instead.
* `authenticate_until` (string): Scheduled Date/Time at which user will be deactivated
* `authentication_method` (string): How is this user authenticated?
* `billing_permission` (boolean): Allow this user to perform operations on the account, payments, and invoices?
* `bypass_user_lifecycle_rules` (boolean): Exempt this user from user lifecycle rules?
* `bypass_site_allowed_ips` (boolean): Allow this user to skip site-wide IP blacklists?
* `dav_permission` (boolean): Can the user connect with WebDAV?
* `desktop_configuration_profile_id` (int64): Desktop Configuration Profile ID assigned directly to this user, if any.
* `preferred_workspace_id` (int64): Workspace ID the user should land in by default when more than one Workspace is available.
* `disabled` (boolean): Is user disabled? Disabled users cannot log in, and do not count for billing purposes. Users can be automatically disabled after an inactivity period via a Site setting or schedule to be deactivated after specific date.
* `filesystem_layout` (string): File system layout
* `ftp_permission` (boolean): Can the user access with FTP/FTPS?
* `header_text` (string): Text to display to the user in the header of the UI
* `integration_centric_profile_id` (int64): Integration Centric Profile ID assigned directly to this user, if any.
* `language` (string): Preferred language
* `notification_daily_send_time` (int64): Hour of the day at which daily notifications should be sent. Can be in range 0 to 23
* `name` (string): User's full name
* `company` (string): User's company
* `notes` (string): Any internal notes on the user
* `office_integration_enabled` (boolean): Enable integration with Office for the web?
* `partner_admin` (boolean): Is this user a Partner administrator?
* `partner_id` (int64): Partner ID if this user belongs to a Partner
* `password_validity_days` (int64): Number of days to allow user to use the same password
* `primary_group_id` (int64): Primary group ID for Group Admin scoping
* `readonly_site_admin` (boolean): Is the user an allowed to view all (non-billing) site configuration for this site?
* `receive_admin_alerts` (boolean): Deprecated. Use notify_on_all_site_warnings and granular failure notification preferences instead.
* `notify_on_all_site_warnings` (boolean): Should the user receive site warnings via email?
* `notify_on_all_sso_failures` (boolean): Should the user receive sso/scim/ldap configuration/sync failures via email?
* `notify_on_all_user_security_events` (boolean): Should the user receive user security events via email?
* `notify_on_all_pending_work_failures` (boolean): Should the user receive pending work failures via email?
* `notify_on_all_siem_http_destination_failures` (boolean): Should the user receive siem failures via email?
* `notify_on_all_sync_failures` (boolean): Should the user receive sync failures via email?
* `notify_on_all_automation_failures` (boolean): Should the user receive automation failures via email?
* `notify_on_all_expectation_failures` (boolean): Should the user receive expectation failures and misses via email?
* `require_login_by` (string): Require user to login by specified date otherwise it will be disabled.
* `require_password_change` (boolean): Is a password change required upon next user login?
* `responsible_group_id` (int64): ID of the internal Group responsible for this Partner User, overriding the Partner default.
* `responsible_user_id` (int64): ID of the internal User responsible for this Partner User, overriding the Partner default.
* `restapi_permission` (boolean): Can this user access the Web app, Desktop app, SDKs, or REST API?  (All of these tools use the API internally, so this is one unified permission set.)
* `s3_compatible_endpoint_permission` (boolean): Can the user access the S3-compatible endpoint? Defaults to true.
* `self_managed` (boolean): Does this user manage it's own credentials or is it a shared/bot user?
* `sftp_permission` (boolean): Can the user access with SFTP?
* `site_admin` (boolean): Is the user an administrator for this site?
* `skip_welcome_screen` (boolean): Skip Welcome page in the UI?
* `ssl_required` (string): SSL required setting
* `ftp_tls_session_reuse_required` (string): FTP TLS session reuse requirement: use_system_setting, always_require, or never_require
* `sso_strategy_id` (int64): SSO (Single Sign On) strategy ID for the user, if applicable.
* `require_2fa` (string): 2FA required setting. `use_system_setting` uses the site-wide setting, including SSO exemptions. `always_require` and `never_require` override the site-wide setting when user-level overrides are allowed.
* `tags` (string): Comma-separated list of Tags for this user. Tags are used for other features, such as UserLifecycleRules, which can target specific tags.  Tags must only contain lowercase letters, numbers, and hyphens.
* `time_zone` (string): User time zone
* `user_root` (string): If filesystem layout is user_root, this path is the root path the user is fixed to for all interfaces. If the filesystem layout is site_root or partner_root, this acts as a root folder only for FTP and SFTP (SFTP applicability also requires a site-wide setting to be set). For partner_root layout, this path is relative to the Partner root folder for all callers and blank opts out of an additional protocol root. In this situation, this path is not applied to the API, Desktop, or Web interface.
* `user_home` (string): Home folder for FTP/SFTP. For users with the partner_root filesystem layout, this path is relative to the Partner root folder. In all other cases, it is an absolute path. Only applies to FTP and SFTP, and not any other interface.
* `workspace_admin` (boolean): Whether the user is an administrator of their own Custom Workspace. Does not reflect administration granted through Permissions.
* `username` (string): User's username
* `workspace_id` (int64): Workspace ID. Only Site Administrators can change this field. Values supplied by Workspace Administrators, Group Administrators, or other non-Site Administrators using `/user` are ignored.
* `clear_2fa` (boolean): If true when changing authentication_method from `password` to `sso`, remove all two-factor methods; ignored in all other cases. Whenever this is true and the user has a two-factor method whose setup is complete, the request requires re-authentication.
* `convert_to_partner_user` (boolean): Required when assigning a Partner to an existing non-Partner user. If true, convert the user by assigning the partner_id provided.


---

## Delete User

```python
files_sdk.user.delete(id, {
  "new_owner_id": 1,
  "revoke_bundles": False
})
```

### Parameters

* `id` (int64): Required - User ID.
* `new_owner_id` (int64): Provide a User ID here to transfer ownership of certain resources such as Automations and Share Links (Bundles) to that new user.
* `revoke_bundles` (boolean): If true, revokes all Share Links owned by the deleted user in every Workspace and Child Site, in the background. Cannot be used with `new_owner_id`.


---

## Trigger 2FA Reset process for user who has lost access to their existing 2FA methods

```python
user = files_sdk.user.find(id)
user.user_2fa_reset()
```

### Parameters

* `id` (int64): Required - User ID.


---

## Resend user welcome email

```python
user = files_sdk.user.find(id)
user.resend_welcome_email()
```

### Parameters

* `id` (int64): Required - User ID.


---

## Unlock user who has been locked out due to failed logins

```python
user = files_sdk.user.find(id)
user.unlock()
```

### Parameters

* `id` (int64): Required - User ID.


---

## Update User

```python
user = files_sdk.user.find(id)
user.update({
  "avatar_delete": False,
  "email": "john.doe@files.com",
  "group_id": 1,
  "group_ids": "example",
  "announcements_read": False,
  "ai_assistant_personality_id": 1,
  "allowed_ips": "10.0.0.0/8\n127.0.0.1",
  "attachments_permission": True,
  "authenticate_until": "2000-01-01T01:00:00Z",
  "authentication_method": "password",
  "billing_permission": False,
  "bypass_user_lifecycle_rules": False,
  "bypass_site_allowed_ips": False,
  "dav_permission": True,
  "desktop_configuration_profile_id": 1,
  "preferred_workspace_id": 1,
  "disabled": True,
  "filesystem_layout": "site_root",
  "ftp_permission": True,
  "header_text": "User-specific message.",
  "integration_centric_profile_id": 1,
  "language": "en",
  "notification_daily_send_time": 18,
  "name": "John Doe",
  "company": "ACME Corp.",
  "notes": "Internal notes on this user.",
  "office_integration_enabled": True,
  "partner_admin": True,
  "partner_id": 1,
  "password_validity_days": 1,
  "primary_group_id": 1,
  "readonly_site_admin": True,
  "receive_admin_alerts": True,
  "notify_on_all_site_warnings": True,
  "notify_on_all_sso_failures": True,
  "notify_on_all_user_security_events": True,
  "notify_on_all_pending_work_failures": True,
  "notify_on_all_siem_http_destination_failures": True,
  "notify_on_all_sync_failures": True,
  "notify_on_all_automation_failures": True,
  "notify_on_all_expectation_failures": True,
  "require_login_by": "2000-01-01T01:00:00Z",
  "require_password_change": True,
  "responsible_group_id": 1,
  "responsible_user_id": 1,
  "restapi_permission": True,
  "s3_compatible_endpoint_permission": True,
  "self_managed": True,
  "sftp_permission": True,
  "site_admin": True,
  "skip_welcome_screen": True,
  "ssl_required": "always_require",
  "ftp_tls_session_reuse_required": "use_system_setting",
  "sso_strategy_id": 1,
  "require_2fa": "always_require",
  "tags": "example",
  "time_zone": "Pacific Time (US & Canada)",
  "user_root": "example",
  "user_home": "example",
  "workspace_admin": True,
  "username": "user",
  "workspace_id": 1,
  "clear_2fa": False,
  "convert_to_partner_user": False
})
```

### Parameters

* `id` (int64): Required - User ID.
* `avatar_file` (file): An image file for your user avatar. Pass bytes, a binary stream, a `files_sdk.Attachment` or a JSON file object. See [File Attachments](../README.md#file-attachments).
* `avatar_delete` (boolean): If true, the avatar will be deleted.
* `change_password` (string): Used for changing a password on an existing user.
* `change_password_confirmation` (string): Optional, but if provided, we will ensure that it matches the value sent in `change_password`.
* `email` (string): User's email.
* `grant_permission` (string): Permission to grant on the User Root upon creation, or on the Workspace root when the User Root is blank. For the Default Workspace, a blank User Root uses the site root. `admin` on a Custom Workspace's root grants Workspace Administrator access; on a subfolder it grants Folder Admin access. Can be blank or `admin`, `full`, `read`, `write`, `list`, `read+write`, `list+write`, or `history`.
* `group_id` (int64): Group ID to associate this user with.
* `group_ids` (string): A list of group ids to associate this user with.  Comma delimited.
* `imported_password_hash` (string): Pre-calculated hash of the user's password. If supplied, this will be used to authenticate the user on first login. Supported hash methods are MD5, SHA1, and SHA256.
* `password` (string): User password.
* `password_confirmation` (string): Optional, but if provided, we will ensure that it matches the value sent in `password`.
* `announcements_read` (boolean): Signifies that the user has read all the announcements in the UI.
* `ai_assistant_personality_id` (int64): AI Assistant Personality ID assigned directly to this user, if any.
* `allowed_ips` (string): A list of allowed IPs if applicable.  Newline delimited
* `attachments_permission` (boolean): DEPRECATED: If `true`, the user can user create Bundles (aka Share Links). Use the bundle permission instead.
* `authenticate_until` (string): Scheduled Date/Time at which user will be deactivated
* `authentication_method` (string): How is this user authenticated?
* `billing_permission` (boolean): Allow this user to perform operations on the account, payments, and invoices?
* `bypass_user_lifecycle_rules` (boolean): Exempt this user from user lifecycle rules?
* `bypass_site_allowed_ips` (boolean): Allow this user to skip site-wide IP blacklists?
* `dav_permission` (boolean): Can the user connect with WebDAV?
* `desktop_configuration_profile_id` (int64): Desktop Configuration Profile ID assigned directly to this user, if any.
* `preferred_workspace_id` (int64): Workspace ID the user should land in by default when more than one Workspace is available.
* `disabled` (boolean): Is user disabled? Disabled users cannot log in, and do not count for billing purposes. Users can be automatically disabled after an inactivity period via a Site setting or schedule to be deactivated after specific date.
* `filesystem_layout` (string): File system layout
* `ftp_permission` (boolean): Can the user access with FTP/FTPS?
* `header_text` (string): Text to display to the user in the header of the UI
* `integration_centric_profile_id` (int64): Integration Centric Profile ID assigned directly to this user, if any.
* `language` (string): Preferred language
* `notification_daily_send_time` (int64): Hour of the day at which daily notifications should be sent. Can be in range 0 to 23
* `name` (string): User's full name
* `company` (string): User's company
* `notes` (string): Any internal notes on the user
* `office_integration_enabled` (boolean): Enable integration with Office for the web?
* `partner_admin` (boolean): Is this user a Partner administrator?
* `partner_id` (int64): Partner ID if this user belongs to a Partner
* `password_validity_days` (int64): Number of days to allow user to use the same password
* `primary_group_id` (int64): Primary group ID for Group Admin scoping
* `readonly_site_admin` (boolean): Is the user an allowed to view all (non-billing) site configuration for this site?
* `receive_admin_alerts` (boolean): Deprecated. Use notify_on_all_site_warnings and granular failure notification preferences instead.
* `notify_on_all_site_warnings` (boolean): Should the user receive site warnings via email?
* `notify_on_all_sso_failures` (boolean): Should the user receive sso/scim/ldap configuration/sync failures via email?
* `notify_on_all_user_security_events` (boolean): Should the user receive user security events via email?
* `notify_on_all_pending_work_failures` (boolean): Should the user receive pending work failures via email?
* `notify_on_all_siem_http_destination_failures` (boolean): Should the user receive siem failures via email?
* `notify_on_all_sync_failures` (boolean): Should the user receive sync failures via email?
* `notify_on_all_automation_failures` (boolean): Should the user receive automation failures via email?
* `notify_on_all_expectation_failures` (boolean): Should the user receive expectation failures and misses via email?
* `require_login_by` (string): Require user to login by specified date otherwise it will be disabled.
* `require_password_change` (boolean): Is a password change required upon next user login?
* `responsible_group_id` (int64): ID of the internal Group responsible for this Partner User, overriding the Partner default.
* `responsible_user_id` (int64): ID of the internal User responsible for this Partner User, overriding the Partner default.
* `restapi_permission` (boolean): Can this user access the Web app, Desktop app, SDKs, or REST API?  (All of these tools use the API internally, so this is one unified permission set.)
* `s3_compatible_endpoint_permission` (boolean): Can the user access the S3-compatible endpoint? Defaults to true.
* `self_managed` (boolean): Does this user manage it's own credentials or is it a shared/bot user?
* `sftp_permission` (boolean): Can the user access with SFTP?
* `site_admin` (boolean): Is the user an administrator for this site?
* `skip_welcome_screen` (boolean): Skip Welcome page in the UI?
* `ssl_required` (string): SSL required setting
* `ftp_tls_session_reuse_required` (string): FTP TLS session reuse requirement: use_system_setting, always_require, or never_require
* `sso_strategy_id` (int64): SSO (Single Sign On) strategy ID for the user, if applicable.
* `require_2fa` (string): 2FA required setting. `use_system_setting` uses the site-wide setting, including SSO exemptions. `always_require` and `never_require` override the site-wide setting when user-level overrides are allowed.
* `tags` (string): Comma-separated list of Tags for this user. Tags are used for other features, such as UserLifecycleRules, which can target specific tags.  Tags must only contain lowercase letters, numbers, and hyphens.
* `time_zone` (string): User time zone
* `user_root` (string): If filesystem layout is user_root, this path is the root path the user is fixed to for all interfaces. If the filesystem layout is site_root or partner_root, this acts as a root folder only for FTP and SFTP (SFTP applicability also requires a site-wide setting to be set). For partner_root layout, this path is relative to the Partner root folder for all callers and blank opts out of an additional protocol root. In this situation, this path is not applied to the API, Desktop, or Web interface.
* `user_home` (string): Home folder for FTP/SFTP. For users with the partner_root filesystem layout, this path is relative to the Partner root folder. In all other cases, it is an absolute path. Only applies to FTP and SFTP, and not any other interface.
* `workspace_admin` (boolean): Whether the user is an administrator of their own Custom Workspace. Does not reflect administration granted through Permissions.
* `username` (string): User's username
* `workspace_id` (int64): Workspace ID. Only Site Administrators can change this field. Values supplied by Workspace Administrators, Group Administrators, or other non-Site Administrators using `/user` are ignored.
* `clear_2fa` (boolean): If true when changing authentication_method from `password` to `sso`, remove all two-factor methods; ignored in all other cases. Whenever this is true and the user has a two-factor method whose setup is complete, the request requires re-authentication.
* `convert_to_partner_user` (boolean): Required when assigning a Partner to an existing non-Partner user. If true, convert the user by assigning the partner_id provided.


---

## Delete User

```python
user = files_sdk.user.find(id)
user.delete({
  "new_owner_id": 1,
  "revoke_bundles": False
})
```

### Parameters

* `id` (int64): Required - User ID.
* `new_owner_id` (int64): Provide a User ID here to transfer ownership of certain resources such as Automations and Share Links (Bundles) to that new user.
* `revoke_bundles` (boolean): If true, revokes all Share Links owned by the deleted user in every Workspace and Child Site, in the background. Cannot be used with `new_owner_id`.
