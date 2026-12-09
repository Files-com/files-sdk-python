# Group

## Example Group Object

The API sends each `Group` record as JSON, such as:

```json
{
  "id": 1,
  "name": "owners",
  "allowed_ips": "10.0.0.0/8\n127.0.0.1",
  "admin_ids": "1",
  "notes": "example",
  "user_ids": "1",
  "usernames": "user",
  "ai_assistant_personality_id": 1,
  "ftp_permission": true,
  "sftp_permission": true,
  "dav_permission": true,
  "restapi_permission": true,
  "s3_compatible_endpoint_permission": true,
  "desktop_configuration_profile_id": 1,
  "integration_centric_profile_id": 1,
  "preferred_workspace_id": 1,
  "site_id": 1,
  "workspace_id": 1
}
```

* `id` (int64): Group ID
* `name` (string): Group name
* `allowed_ips` (string): A list of allowed IPs if applicable.  Newline delimited
* `admin_ids` (string): Comma-delimited list of Group Admin user IDs. These users are also group members and are included in `user_ids`.
* `notes` (string): Notes about this group
* `user_ids` (string): Comma-delimited list of user IDs who belong to this group, including all Group Admins.
* `usernames` (string): Comma-delimited list of usernames who belong to this group (separated by commas)
* `ai_assistant_personality_id` (int64): AI Assistant Personality ID assigned to this Group, if any. Users in the Group inherit it unless a direct per-user or Partner assignment overrides it.
* `ftp_permission` (boolean): If true, users in this group can use FTP to login.  This will override a false value of `ftp_permission` on the user level.
* `sftp_permission` (boolean): If true, users in this group can use SFTP to login.  This will override a false value of `sftp_permission` on the user level.
* `dav_permission` (boolean): If true, users in this group can use WebDAV to login.  This will override a false value of `dav_permission` on the user level.
* `restapi_permission` (boolean): If true, users in this group can use the REST API to login.  This will override a false value of `restapi_permission` on the user level.
* `s3_compatible_endpoint_permission` (boolean): If true, users in this group can access the S3-compatible endpoint. This will override a false value of `s3_compatible_endpoint_permission` on the user level. Defaults to false.
* `desktop_configuration_profile_id` (int64): Desktop Configuration Profile ID assigned to this Group, if any. Users in the Group inherit it unless a direct per-user assignment overrides it.
* `integration_centric_profile_id` (int64): Integration Centric Profile ID assigned to this Group, if any. Users in the Group inherit it unless a direct per-user assignment overrides it.
* `preferred_workspace_id` (int64): Custom Workspace a new Group member will use as their Preferred Workspace if they have no saved preference. The Group must have a Permission in that Workspace.
* `site_id` (int64): Site ID
* `workspace_id` (int64): Workspace ID

The functions below use the module's settings. Each is also a method of a client's
`client.group` resource, such as
`client.group.list(...)`,
which uses that client's configuration instead.


---

## List Groups

```python
files_sdk.group.list({
  "include_parent_site_groups": False,
  "include_default_workspace_groups": False
})
```

### Parameters

* `cursor` (string): Used for pagination.  When a list request has more records available, cursors are provided in the response headers `X-Files-Cursor-Next` and `X-Files-Cursor-Prev`.  Send one of those cursor value here to resume an existing list from the next available record.  Note: many of our SDKs have iterator methods that will automatically handle cursor-based pagination.
* `per_page` (int64): Number of records to show per page.  (Max: 10000, 1,000 or less is recommended).
* `sort_by` (object): If set, sort records by the specified field in either `asc` or `desc` direction. Valid fields are `site_id`, `workspace_id` or `name`.
* `filter` (object): If set, return records where the specified field is equal to the supplied value. Valid fields are `name` and `workspace_id`. Valid field combinations are `[ workspace_id, name ]`.
* `filter_prefix` (object): If set, return records where the specified field is prefixed by the supplied value. Valid fields are `name`.
* `ids` (string): Comma-separated list of group ids to include in results.
* `include_parent_site_groups` (boolean): Include groups from the parent site.
* `include_default_workspace_groups` (boolean): When scoped to a Custom Workspace, include Default Workspace groups that have permissions in that Workspace. Available to Site Administrators, and to Workspace Administrators and Folder Admins in that Workspace when the site shares its Default Workspace directory with Workspaces.


---

## Show Group

```python
files_sdk.group.find(id)
```

### Parameters

* `id` (int64): Required - Group ID.


---

## Create Group

```python
files_sdk.group.create({
  "notes": "example",
  "user_ids": "1",
  "admin_ids": "1",
  "ai_assistant_personality_id": 1,
  "ftp_permission": True,
  "sftp_permission": True,
  "dav_permission": True,
  "restapi_permission": True,
  "s3_compatible_endpoint_permission": True,
  "desktop_configuration_profile_id": 1,
  "integration_centric_profile_id": 1,
  "allowed_ips": "10.0.0.0/8\n127.0.0.1",
  "name": "name",
  "workspace_id": 0
})
```

### Parameters

* `notes` (string): Group notes.
* `user_ids` (string): A list of group member user IDs. Users listed in `admin_ids` are also members, even if omitted from this list. If sent as a string, use a comma-delimited list.
* `admin_ids` (string): A list of Group Admin user IDs. Each listed user is also a group member and receives the group's access, even if omitted from `user_ids`. If sent as a string, use a comma-delimited list.
* `ai_assistant_personality_id` (int64): AI Assistant Personality ID assigned to this Group, if any. Users in the Group inherit it unless a direct per-user or Partner assignment overrides it.
* `ftp_permission` (boolean): If true, users in this group can use FTP to login.  This will override a false value of `ftp_permission` on the user level.
* `sftp_permission` (boolean): If true, users in this group can use SFTP to login.  This will override a false value of `sftp_permission` on the user level.
* `dav_permission` (boolean): If true, users in this group can use WebDAV to login.  This will override a false value of `dav_permission` on the user level.
* `restapi_permission` (boolean): If true, users in this group can use the REST API to login.  This will override a false value of `restapi_permission` on the user level.
* `s3_compatible_endpoint_permission` (boolean): If true, users in this group can access the S3-compatible endpoint. This will override a false value of `s3_compatible_endpoint_permission` on the user level. Defaults to false.
* `desktop_configuration_profile_id` (int64): Desktop Configuration Profile ID assigned to this Group, if any. Users in the Group inherit it unless a direct per-user assignment overrides it.
* `integration_centric_profile_id` (int64): Integration Centric Profile ID assigned to this Group, if any. Users in the Group inherit it unless a direct per-user assignment overrides it.
* `allowed_ips` (string): A list of allowed IPs if applicable.  Newline delimited
* `name` (string): Required - Group name.
* `workspace_id` (int64): Workspace ID


---

## Update Group

```python
files_sdk.group.update(id, {
  "notes": "example",
  "user_ids": "1",
  "admin_ids": "1",
  "ai_assistant_personality_id": 1,
  "ftp_permission": True,
  "sftp_permission": True,
  "dav_permission": True,
  "restapi_permission": True,
  "s3_compatible_endpoint_permission": True,
  "desktop_configuration_profile_id": 1,
  "integration_centric_profile_id": 1,
  "allowed_ips": "10.0.0.0/8\n127.0.0.1",
  "name": "owners",
  "preferred_workspace_id": 1
})
```

### Parameters

* `id` (int64): Required - Group ID.
* `notes` (string): Group notes.
* `user_ids` (string): A list of group member user IDs. Users listed in `admin_ids` are also members, even if omitted from this list. If sent as a string, use a comma-delimited list.
* `admin_ids` (string): A list of Group Admin user IDs. Each listed user is also a group member and receives the group's access, even if omitted from `user_ids`. If sent as a string, use a comma-delimited list.
* `ai_assistant_personality_id` (int64): AI Assistant Personality ID assigned to this Group, if any. Users in the Group inherit it unless a direct per-user or Partner assignment overrides it.
* `ftp_permission` (boolean): If true, users in this group can use FTP to login.  This will override a false value of `ftp_permission` on the user level.
* `sftp_permission` (boolean): If true, users in this group can use SFTP to login.  This will override a false value of `sftp_permission` on the user level.
* `dav_permission` (boolean): If true, users in this group can use WebDAV to login.  This will override a false value of `dav_permission` on the user level.
* `restapi_permission` (boolean): If true, users in this group can use the REST API to login.  This will override a false value of `restapi_permission` on the user level.
* `s3_compatible_endpoint_permission` (boolean): If true, users in this group can access the S3-compatible endpoint. This will override a false value of `s3_compatible_endpoint_permission` on the user level. Defaults to false.
* `desktop_configuration_profile_id` (int64): Desktop Configuration Profile ID assigned to this Group, if any. Users in the Group inherit it unless a direct per-user assignment overrides it.
* `integration_centric_profile_id` (int64): Integration Centric Profile ID assigned to this Group, if any. Users in the Group inherit it unless a direct per-user assignment overrides it.
* `allowed_ips` (string): A list of allowed IPs if applicable.  Newline delimited
* `name` (string): Group name.
* `preferred_workspace_id` (int64): Custom Workspace a new Group member will use as their Preferred Workspace if they have no saved preference. The Group must have a Permission in that Workspace.


---

## Delete Group

```python
files_sdk.group.delete(id)
```

### Parameters

* `id` (int64): Required - Group ID.


---

## Update Group

```python
group = files_sdk.group.find(id)
group.update({
  "notes": "example",
  "user_ids": "1",
  "admin_ids": "1",
  "ai_assistant_personality_id": 1,
  "ftp_permission": True,
  "sftp_permission": True,
  "dav_permission": True,
  "restapi_permission": True,
  "s3_compatible_endpoint_permission": True,
  "desktop_configuration_profile_id": 1,
  "integration_centric_profile_id": 1,
  "allowed_ips": "10.0.0.0/8\n127.0.0.1",
  "name": "owners",
  "preferred_workspace_id": 1
})
```

### Parameters

* `id` (int64): Required - Group ID.
* `notes` (string): Group notes.
* `user_ids` (string): A list of group member user IDs. Users listed in `admin_ids` are also members, even if omitted from this list. If sent as a string, use a comma-delimited list.
* `admin_ids` (string): A list of Group Admin user IDs. Each listed user is also a group member and receives the group's access, even if omitted from `user_ids`. If sent as a string, use a comma-delimited list.
* `ai_assistant_personality_id` (int64): AI Assistant Personality ID assigned to this Group, if any. Users in the Group inherit it unless a direct per-user or Partner assignment overrides it.
* `ftp_permission` (boolean): If true, users in this group can use FTP to login.  This will override a false value of `ftp_permission` on the user level.
* `sftp_permission` (boolean): If true, users in this group can use SFTP to login.  This will override a false value of `sftp_permission` on the user level.
* `dav_permission` (boolean): If true, users in this group can use WebDAV to login.  This will override a false value of `dav_permission` on the user level.
* `restapi_permission` (boolean): If true, users in this group can use the REST API to login.  This will override a false value of `restapi_permission` on the user level.
* `s3_compatible_endpoint_permission` (boolean): If true, users in this group can access the S3-compatible endpoint. This will override a false value of `s3_compatible_endpoint_permission` on the user level. Defaults to false.
* `desktop_configuration_profile_id` (int64): Desktop Configuration Profile ID assigned to this Group, if any. Users in the Group inherit it unless a direct per-user assignment overrides it.
* `integration_centric_profile_id` (int64): Integration Centric Profile ID assigned to this Group, if any. Users in the Group inherit it unless a direct per-user assignment overrides it.
* `allowed_ips` (string): A list of allowed IPs if applicable.  Newline delimited
* `name` (string): Group name.
* `preferred_workspace_id` (int64): Custom Workspace a new Group member will use as their Preferred Workspace if they have no saved preference. The Group must have a Permission in that Workspace.


---

## Delete Group

```python
group = files_sdk.group.find(id)
group.delete()
```

### Parameters

* `id` (int64): Required - Group ID.
