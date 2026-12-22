# Partner

## Example Partner Object

The API sends each `Partner` record as JSON, such as:

```json
{
  "allow_bypassing_2fa_policies": false,
  "allowed_ips": "10.0.0.0/8\n127.0.0.1",
  "allow_credential_changes": false,
  "allow_providing_gpg_keys": false,
  "allow_user_creation": false,
  "cc_emails_to_responsible_party": false,
  "connections": [
    {
      "id": 1,
      "role": "guest",
      "site_id": 2,
      "site_name": "Acme Site",
      "mount_path": "_/Sites/2"
    }
  ],
  "id": 1,
  "ai_assistant_personality_id": 1,
  "workspace_id": 1,
  "name": "Acme Corp",
  "notes": "This is a note about the partner.",
  "partner_admin_ids": [
    1,
    2,
    3
  ],
  "partner_channel_template_id": 1,
  "partner_channel_template_ids": [
    1,
    2
  ],
  "partnership_role": "host",
  "responsible_group_id": 1,
  "responsible_user_id": 1,
  "root_folder": "/AcmeCorp",
  "show_partner_channel_home_page": false,
  "tags": "example",
  "user_ids": [
    1,
    2,
    3
  ]
}
```

* `allow_bypassing_2fa_policies` (boolean): Allow Partner Admins to change Two-Factor Authentication requirements for Partner Users.
* `allowed_ips` (string): A list of allowed IPs for this Partner. Newline delimited. Partner User IP access is allowed when the IP matches the Partner, User, or Site allowed IP lists.
* `allow_credential_changes` (boolean): Allow Partner Admins to change usernames and email addresses, and change or reset credentials, for users belonging to this Partner.
* `allow_providing_gpg_keys` (boolean): Allow Partner Admins to provide GPG keys.
* `allow_user_creation` (boolean): Allow Partner Admins to create users.
* `cc_emails_to_responsible_party` (boolean): When `true`, the responsible User or Group receives eligible email copies for Partner Users without their own Responsible Party. Welcome emails trigger a separate onboarding notice. Password recovery links, email verification codes, and signed export links go only to the primary email address.
* `connections` (array(object)): Approved Connected Sites relationships for this Partner, in both directions. Empty when this Partner has no connections. Read-only.
* `id` (int64): The unique ID of the Partner.
* `ai_assistant_personality_id` (int64): AI Assistant Personality ID assigned to this Partner, if any. Users in the Partner inherit it unless a direct per-user assignment overrides it.
* `workspace_id` (int64): ID of the Workspace associated with this Partner.
* `name` (string): The name of the Partner.
* `notes` (string): Notes about this Partner.
* `partner_admin_ids` (array(int64)): Array of User IDs that are Partner Admins for this Partner.
* `partner_channel_template_id` (int64): First assigned Partner Channel Template ID, for compatibility. Use partner_channel_template_ids for all assignments. Writing this field replaces all assignments with this one Template; null removes all assignments. The list takes precedence when both fields are provided.
* `partner_channel_template_ids` (array(int64)): IDs of Partner Channel Templates assigned to this Partner, in the same Site and Workspace. Providing this replaces all assignments; an empty array removes all assignments. Each Template maintains its own Channel. Unassigned Channels remain in place as manually managed Channels.
* `partnership_role` (string): This site's role for this Partner in Connected Sites relationships. `host` is a Partner this site configured. `guest` is a Partner created by approving another site's connection request; it has no root folder and cannot hold users, permissions, or Partner Channels, or host a connection. `host_and_guest` is a configured Partner that is also the guest side of a connection. Promote a `guest` Partner by setting this to `host_and_guest` together with a `root_folder`.
* `responsible_group_id` (int64): ID of the Group responsible for this Partner.
* `responsible_user_id` (int64): ID of the User responsible for this Partner.
* `root_folder` (string): The root folder path for this Partner.
* `show_partner_channel_home_page` (boolean): Show Partner users a simplified home page built from this Partner's Channels.
* `tags` (string): Comma-separated list of Tags for this Partner. Tags are used for other features, such as UserLifecycleRules, which can target specific tags.  Tags must only contain lowercase letters, numbers, and hyphens.
* `user_ids` (array(int64)): Array of User IDs that belong to this Partner.

The functions below use the module's settings. Each is also a method of a client's
`client.partner` resource, such as
`client.partner.list(...)`,
which uses that client's configuration instead.


---

## List Partners

```python
files_sdk.partner.list()
```

### Parameters

* `cursor` (string): Used for pagination.  When a list request has more records available, cursors are provided in the response headers `X-Files-Cursor-Next` and `X-Files-Cursor-Prev`.  Send one of those cursor value here to resume an existing list from the next available record.  Note: many of our SDKs have iterator methods that will automatically handle cursor-based pagination.
* `per_page` (int64): Number of records to show per page.  (Max: 10000, 1,000 or less is recommended).
* `sort_by` (object): If set, sort records by the specified field in either `asc` or `desc` direction. Valid fields are `workspace_id` and `name`.
* `filter` (object): If set, return records where the specified field is equal to the supplied value. Valid fields are `workspace_id`.


---

## Show Partner

```python
files_sdk.partner.find(id)
```

### Parameters

* `id` (int64): Required - Partner ID.


---

## Create Partner

```python
files_sdk.partner.create({
  "ai_assistant_personality_id": 1,
  "allowed_ips": "10.0.0.0/8\n127.0.0.1",
  "allow_bypassing_2fa_policies": False,
  "allow_credential_changes": False,
  "allow_providing_gpg_keys": False,
  "allow_user_creation": False,
  "cc_emails_to_responsible_party": False,
  "notes": "This is a note about the partner.",
  "partner_channel_template_id": 1,
  "partner_channel_template_ids": [1, 2],
  "responsible_group_id": 1,
  "responsible_user_id": 1,
  "show_partner_channel_home_page": False,
  "tags": "example",
  "name": "Acme Corp",
  "root_folder": "/AcmeCorp",
  "workspace_id": 1
})
```

### Parameters

* `ai_assistant_personality_id` (int64): AI Assistant Personality ID assigned to this Partner, if any. Users in the Partner inherit it unless a direct per-user assignment overrides it.
* `allowed_ips` (string): A list of allowed IPs for this Partner. Newline delimited. Partner User IP access is allowed when the IP matches the Partner, User, or Site allowed IP lists.
* `allow_bypassing_2fa_policies` (boolean): Allow Partner Admins to change Two-Factor Authentication requirements for Partner Users.
* `allow_credential_changes` (boolean): Allow Partner Admins to change usernames and email addresses, and change or reset credentials, for users belonging to this Partner.
* `allow_providing_gpg_keys` (boolean): Allow Partner Admins to provide GPG keys.
* `allow_user_creation` (boolean): Allow Partner Admins to create users.
* `cc_emails_to_responsible_party` (boolean): When `true`, the responsible User or Group receives eligible email copies for Partner Users without their own Responsible Party. Welcome emails trigger a separate onboarding notice. Password recovery links, email verification codes, and signed export links go only to the primary email address.
* `notes` (string): Notes about this Partner.
* `partner_channel_template_id` (int64): First assigned Partner Channel Template ID, for compatibility. Use partner_channel_template_ids for all assignments. Writing this field replaces all assignments with this one Template; null removes all assignments. The list takes precedence when both fields are provided.
* `partner_channel_template_ids` (array(int64)): IDs of Partner Channel Templates assigned to this Partner, in the same Site and Workspace. Providing this replaces all assignments; an empty array removes all assignments. Each Template maintains its own Channel. Unassigned Channels remain in place as manually managed Channels.
* `responsible_group_id` (int64): ID of the Group responsible for this Partner.
* `responsible_user_id` (int64): ID of the User responsible for this Partner.
* `show_partner_channel_home_page` (boolean): Show Partner users a simplified home page built from this Partner's Channels.
* `tags` (string): Comma-separated list of Tags for this Partner. Tags are used for other features, such as UserLifecycleRules, which can target specific tags.  Tags must only contain lowercase letters, numbers, and hyphens.
* `name` (string): Required - The name of the Partner.
* `root_folder` (string): Required - The root folder path for this Partner.
* `workspace_id` (int64): ID of the Workspace associated with this Partner.


---

## Update Partner

```python
files_sdk.partner.update(id, {
  "ai_assistant_personality_id": 1,
  "allowed_ips": "10.0.0.0/8\n127.0.0.1",
  "allow_bypassing_2fa_policies": False,
  "allow_credential_changes": False,
  "allow_providing_gpg_keys": False,
  "allow_user_creation": False,
  "cc_emails_to_responsible_party": False,
  "notes": "This is a note about the partner.",
  "partner_channel_template_id": 1,
  "partner_channel_template_ids": [1, 2],
  "responsible_group_id": 1,
  "responsible_user_id": 1,
  "show_partner_channel_home_page": False,
  "tags": "example",
  "name": "Acme Corp",
  "partnership_role": "host",
  "root_folder": "/AcmeCorp"
})
```

### Parameters

* `id` (int64): Required - Partner ID.
* `ai_assistant_personality_id` (int64): AI Assistant Personality ID assigned to this Partner, if any. Users in the Partner inherit it unless a direct per-user assignment overrides it.
* `allowed_ips` (string): A list of allowed IPs for this Partner. Newline delimited. Partner User IP access is allowed when the IP matches the Partner, User, or Site allowed IP lists.
* `allow_bypassing_2fa_policies` (boolean): Allow Partner Admins to change Two-Factor Authentication requirements for Partner Users.
* `allow_credential_changes` (boolean): Allow Partner Admins to change usernames and email addresses, and change or reset credentials, for users belonging to this Partner.
* `allow_providing_gpg_keys` (boolean): Allow Partner Admins to provide GPG keys.
* `allow_user_creation` (boolean): Allow Partner Admins to create users.
* `cc_emails_to_responsible_party` (boolean): When `true`, the responsible User or Group receives eligible email copies for Partner Users without their own Responsible Party. Welcome emails trigger a separate onboarding notice. Password recovery links, email verification codes, and signed export links go only to the primary email address.
* `notes` (string): Notes about this Partner.
* `partner_channel_template_id` (int64): First assigned Partner Channel Template ID, for compatibility. Use partner_channel_template_ids for all assignments. Writing this field replaces all assignments with this one Template; null removes all assignments. The list takes precedence when both fields are provided.
* `partner_channel_template_ids` (array(int64)): IDs of Partner Channel Templates assigned to this Partner, in the same Site and Workspace. Providing this replaces all assignments; an empty array removes all assignments. Each Template maintains its own Channel. Unassigned Channels remain in place as manually managed Channels.
* `responsible_group_id` (int64): ID of the Group responsible for this Partner.
* `responsible_user_id` (int64): ID of the User responsible for this Partner.
* `show_partner_channel_home_page` (boolean): Show Partner users a simplified home page built from this Partner's Channels.
* `tags` (string): Comma-separated list of Tags for this Partner. Tags are used for other features, such as UserLifecycleRules, which can target specific tags.  Tags must only contain lowercase letters, numbers, and hyphens.
* `name` (string): The name of the Partner.
* `partnership_role` (string): This site's role for this Partner in Connected Sites relationships. `host` is a Partner this site configured. `guest` is a Partner created by approving another site's connection request; it has no root folder and cannot hold users, permissions, or Partner Channels, or host a connection. `host_and_guest` is a configured Partner that is also the guest side of a connection. Promote a `guest` Partner by setting this to `host_and_guest` together with a `root_folder`.
* `root_folder` (string): The root folder path for this Partner.


---

## Delete Partner

```python
files_sdk.partner.delete(id)
```

### Parameters

* `id` (int64): Required - Partner ID.


---

## Update Partner

```python
partner = files_sdk.partner.find(id)
partner.update({
  "ai_assistant_personality_id": 1,
  "allowed_ips": "10.0.0.0/8\n127.0.0.1",
  "allow_bypassing_2fa_policies": False,
  "allow_credential_changes": False,
  "allow_providing_gpg_keys": False,
  "allow_user_creation": False,
  "cc_emails_to_responsible_party": False,
  "notes": "This is a note about the partner.",
  "partner_channel_template_id": 1,
  "partner_channel_template_ids": [1, 2],
  "responsible_group_id": 1,
  "responsible_user_id": 1,
  "show_partner_channel_home_page": False,
  "tags": "example",
  "name": "Acme Corp",
  "partnership_role": "host",
  "root_folder": "/AcmeCorp"
})
```

### Parameters

* `id` (int64): Required - Partner ID.
* `ai_assistant_personality_id` (int64): AI Assistant Personality ID assigned to this Partner, if any. Users in the Partner inherit it unless a direct per-user assignment overrides it.
* `allowed_ips` (string): A list of allowed IPs for this Partner. Newline delimited. Partner User IP access is allowed when the IP matches the Partner, User, or Site allowed IP lists.
* `allow_bypassing_2fa_policies` (boolean): Allow Partner Admins to change Two-Factor Authentication requirements for Partner Users.
* `allow_credential_changes` (boolean): Allow Partner Admins to change usernames and email addresses, and change or reset credentials, for users belonging to this Partner.
* `allow_providing_gpg_keys` (boolean): Allow Partner Admins to provide GPG keys.
* `allow_user_creation` (boolean): Allow Partner Admins to create users.
* `cc_emails_to_responsible_party` (boolean): When `true`, the responsible User or Group receives eligible email copies for Partner Users without their own Responsible Party. Welcome emails trigger a separate onboarding notice. Password recovery links, email verification codes, and signed export links go only to the primary email address.
* `notes` (string): Notes about this Partner.
* `partner_channel_template_id` (int64): First assigned Partner Channel Template ID, for compatibility. Use partner_channel_template_ids for all assignments. Writing this field replaces all assignments with this one Template; null removes all assignments. The list takes precedence when both fields are provided.
* `partner_channel_template_ids` (array(int64)): IDs of Partner Channel Templates assigned to this Partner, in the same Site and Workspace. Providing this replaces all assignments; an empty array removes all assignments. Each Template maintains its own Channel. Unassigned Channels remain in place as manually managed Channels.
* `responsible_group_id` (int64): ID of the Group responsible for this Partner.
* `responsible_user_id` (int64): ID of the User responsible for this Partner.
* `show_partner_channel_home_page` (boolean): Show Partner users a simplified home page built from this Partner's Channels.
* `tags` (string): Comma-separated list of Tags for this Partner. Tags are used for other features, such as UserLifecycleRules, which can target specific tags.  Tags must only contain lowercase letters, numbers, and hyphens.
* `name` (string): The name of the Partner.
* `partnership_role` (string): This site's role for this Partner in Connected Sites relationships. `host` is a Partner this site configured. `guest` is a Partner created by approving another site's connection request; it has no root folder and cannot hold users, permissions, or Partner Channels, or host a connection. `host_and_guest` is a configured Partner that is also the guest side of a connection. Promote a `guest` Partner by setting this to `host_and_guest` together with a `root_folder`.
* `root_folder` (string): The root folder path for this Partner.


---

## Delete Partner

```python
partner = files_sdk.partner.find(id)
partner.delete()
```

### Parameters

* `id` (int64): Required - Partner ID.
