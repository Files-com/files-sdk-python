# Automation

## Example Automation Object

The API sends each `Automation` record as JSON, such as:

```json
{
  "id": 1,
  "workspace_id": 1,
  "always_serialize_jobs": true,
  "always_overwrite_size_matching_files": true,
  "automation": "create_folder",
  "converted_automation_id": 1,
  "deleted": true,
  "description": "example",
  "definition": {
    "schema_version": 1,
    "nodes": [
      {
        "id": "trigger",
        "type": "trigger_manual"
      },
      {
        "id": "create_reports",
        "type": "create_folder",
        "config": {
          "destinations": [
            "reports/"
          ]
        }
      }
    ],
    "edges": [
      {
        "from": "trigger",
        "to": "create_reports"
      }
    ]
  },
  "application_actions": "example",
  "destination_replace_from": "example",
  "destination_replace_to": "example",
  "destinations": [
    "destination"
  ],
  "disabled": true,
  "exclude_pattern": "path/to/exclude/*",
  "import_urls": [
    {
      "name": "users.json",
      "url": "https://example.com/users",
      "method": "post",
      "headers": {
        "Content-Type": "application/json"
      },
      "content": {
        "group": "support"
      }
    }
  ],
  "inbound_email_address": "example-automation-abc123@inbox.files.com",
  "flatten_destination_structure": true,
  "group_ids": [
    1,
    2
  ],
  "ignore_locked_folders": true,
  "interval": "week",
  "last_modified_at": "2000-01-01T01:00:00Z",
  "legacy_folder_matching": false,
  "name": "example",
  "original_automation_id": 1,
  "overwrite_files": true,
  "path": "example",
  "path_time_zone": "Eastern Time (US & Canada)",
  "version": 1,
  "recurring_day": 25,
  "recurring_days": [
    1,
    15
  ],
  "schedule_id": 1,
  "retry_on_failure_interval_in_minutes": 60,
  "retry_on_failure_number_of_attempts": 10,
  "schedule": {
    "days_of_week": [
      0,
      2,
      4
    ],
    "times_of_day": [
      "06:30",
      "14:30"
    ],
    "time_zone": "Eastern Time (US & Canada)"
  },
  "human_readable_schedule": "Triggered every Monday, Wednesday at 6:30 AM,\n  2:30 PM Eastern Time (US & Canada) TZ",
  "schedule_days_of_week": [
    0,
    2,
    4
  ],
  "schedule_interval_minutes": 15,
  "schedule_times_of_day": [
    "06:30",
    "14:30"
  ],
  "schedule_time_zone": "Eastern Time (US & Canada)",
  "source": "example",
  "shared_trigger_user_ids": [
    1
  ],
  "shared_trigger_group_ids": [
    1
  ],
  "shared_trigger_partner_ids": [
    1
  ],
  "sync_ids": [
    1,
    2
  ],
  "trigger_actions": [
    "create"
  ],
  "trigger": "daily",
  "user_id": 1,
  "user_ids": [
    1,
    2
  ],
  "value": {
    "limit": "1"
  },
  "webhook_url": "https://app.files.com/api/webhooks/abc123",
  "holiday_region": "us_dc"
}
```

* `id` (int64): Automation ID
* `workspace_id` (int64): Workspace ID
* `always_serialize_jobs` (boolean): Ordinarily, we will allow automation runs to run in parallel for non-scheduled automations. If this flag is `true` we will force automation runs to be serialized (run one at a time, one after another). This can resolve some issues with race conditions on remote systems at the cost of some performance.
* `always_overwrite_size_matching_files` (boolean): Ordinarily, files with identical size in the source and destination will be skipped from copy operations to prevent wasted transfer.  If this flag is `true` we will overwrite the destination file always.  Note that this may cause large amounts of wasted transfer usage.  This setting has no effect unless `overwrite_files` is also set to `true`.
* `automation` (string): Automation type
* `converted_automation_id` (int64): ID of this v1 Automation's converted v2 copy, when present.
* `deleted` (boolean): Indicates if the automation has been deleted.
* `description` (string): Description for the this Automation.
* `definition` (object): Automation v2 graph definition.
* `application_actions` (object): Normalized application action metadata keyed by pinned action fingerprint.
* `destination_replace_from` (string): If set, this string in the destination path will be replaced with the value in `destination_replace_to`.
* `destination_replace_to` (string): If set, this string will replace the value `destination_replace_from` in the destination filename. You can use special patterns here.
* `destinations` (array(string)): Destination Paths
* `disabled` (boolean): If true, this automation will not run.
* `exclude_pattern` (string): If set, this glob pattern will exclude files from the automation. Supports globs, except on remote mounts.
* `import_urls` (array(object)): List of URLs to be imported and names to be used.
* `inbound_email_address` (string): If trigger is `email`, this is the address that triggers the Automation.
* `flatten_destination_structure` (boolean): Normally copy and move automations that use globs will implicitly preserve the source folder structure in the destination.  If this flag is `true`, the source folder structure will be flattened in the destination.  This is useful for copying or moving files from multiple folders into a single destination folder.
* `group_ids` (array(int64)): IDs of Groups for the Automation (i.e. who to Request File from)
* `ignore_locked_folders` (boolean): If true, the Lock Folders behavior will be disregarded for automated actions.
* `interval` (string): If trigger is `daily`, this specifies how often to run this automation.  One of: `day`, `week`, `week_end`, `month`, `month_end`, `quarter`, `quarter_end`, `year`, `year_end`
* `last_modified_at` (date-time): Time when automation was last modified. Does not change for name or description updates.
* `legacy_folder_matching` (boolean): If `true`, use the legacy behavior for this automation, where it can operate on folders in addition to just files.  This behavior no longer works and should not be used.
* `name` (string): Name for this automation.
* `original_automation_id` (int64): ID of the retained v1 Automation for a converted Automation. Re-enable that v1 Automation to pause this copy and revert the conversion.
* `overwrite_files` (boolean): If true, existing files will be overwritten with new files on Move/Copy automations.  Note: by default files will not be overwritten on Copy automations if they appear to be the same file size as the newly incoming file.  Use the `always_overwrite_size_matching_files` option in conjunction with `overwrite_files` to override this behavior and overwrite files no matter what.
* `path` (string): Path on which this Automation runs.  Supports globs, except on remote mounts. This must be slash-delimited, but it must neither start nor end with a slash. Maximum of 5000 characters.
* `path_time_zone` (string): Timezone to use when rendering timestamps in paths.
* `version` (int64): Current Automation v2 definition version.
* `recurring_day` (int64): If trigger type is `daily`, this specifies a day number to run in one of the supported intervals: `week`, `month`, `quarter`, `year`.
* `recurring_days` (array(int64)): If trigger type is `daily`, this specifies one or more day numbers to run in one of the supported intervals: `week`, `month`, `quarter`, `year`.
* `schedule_id` (int64): If trigger is `custom_schedule`, the reusable Schedule used instead of the automation's schedule fields.
* `retry_on_failure_interval_in_minutes` (int64): If the Automation fails, retry at this interval (in minutes).  Acceptable values are 5 through 1440 (one day).  Set to null to disable.
* `retry_on_failure_number_of_attempts` (int64): If the Automation fails, retry at most this many times.  Maximum allowed value: 10.  Set to null to disable.
* `schedule` (object): If trigger is `custom_schedule`, Custom schedule description for when the automation should be run in json format.
* `human_readable_schedule` (string): If trigger is `custom_schedule` or `daily` with times, Human readable schedule description for when the automation should be run.
* `schedule_days_of_week` (array(int64)): If trigger is `custom_schedule`, Custom schedule description for when the automation should be run. 0 is Sunday, 1 is Monday, etc.
* `schedule_interval_minutes` (int64): Run every N minutes (1–59, subject to the Site plan minimum). Use by itself with `custom_schedule`. For v2 Automations, set this field in the Scheduled trigger's definition.
* `schedule_times_of_day` (array(string)): Times of day to run in HH:MM format (24-hour). For `custom_schedule`, run at these times on specified days of week. For `daily`, run at these times on the scheduled interval date.
* `schedule_time_zone` (string): Time zone for the schedule. If not set, times are interpreted as UTC.
* `source` (string): Source path/glob.  See Automation docs for exact description, but this is used to filter for files in the `path` to find files to operate on. Supports globs, except on remote mounts.
* `shared_trigger_user_ids` (array(int64)): Users who can start this Shared Workflow.
* `shared_trigger_group_ids` (array(int64)): Groups whose members can start this Shared Workflow.
* `shared_trigger_partner_ids` (array(int64)): Partners whose users can start this Shared Workflow.
* `sync_ids` (array(int64)): IDs of Syncs to run by this Automation.
* `trigger_actions` (array(string)): If trigger is `action`, this is the list of action types on which to trigger the automation. Valid actions are create, copy, move, archived_delete, update, read, destroy
* `trigger` (string): How this automation is triggered to run.
* `user_id` (int64): User ID of the Automation's creator.
* `user_ids` (array(int64)): IDs of Users for the Automation (i.e. who to Request File from)
* `value` (object): A Hash of attributes specific to the automation type.
* `webhook_url` (string): If trigger is `webhook`, this is the URL to start the Automation. For a v2 webhook configured to upload a file, POST multipart form data with a single `file` part or send a raw body with the `X-Files-Filename` header. A JSON body is saved as `payload.json` when the header is omitted.
* `holiday_region` (string): Skip the automation if there is a formal, observed holiday for this region.

The functions below use the module's settings. Each is also a method of a client's
`client.automation` resource, such as
`client.automation.list(...)`,
which uses that client's configuration instead.


---

## List Automations

```python
files_sdk.automation.list()
```

### Parameters

* `cursor` (string): Used for pagination.  When a list request has more records available, cursors are provided in the response headers `X-Files-Cursor-Next` and `X-Files-Cursor-Prev`.  Send one of those cursor value here to resume an existing list from the next available record.  Note: many of our SDKs have iterator methods that will automatically handle cursor-based pagination.
* `per_page` (int64): Number of records to show per page.  (Max: 10000, 1,000 or less is recommended).
* `sort_by` (object): If set, sort records by the specified field in either `asc` or `desc` direction. Valid fields are `workspace_id`, `name`, `automation`, `last_modified_at` or `disabled`.
* `filter` (object): If set, return records where the specified field is equal to the supplied value. Valid fields are `disabled`, `last_modified_at`, `workspace_id` or `automation`. Valid field combinations are `[ disabled, last_modified_at ]`, `[ workspace_id, disabled ]`, `[ disabled, automation ]`, `[ workspace_id, last_modified_at ]`, `[ automation, last_modified_at ]`, `[ workspace_id, automation ]`, `[ workspace_id, disabled, last_modified_at ]`, `[ disabled, automation, last_modified_at ]`, `[ workspace_id, disabled, automation ]`, `[ workspace_id, automation, last_modified_at ]` or `[ workspace_id, disabled, automation, last_modified_at ]`.
* `filter_gt` (object): If set, return records where the specified field is greater than the supplied value. Valid fields are `last_modified_at`.
* `filter_gteq` (object): If set, return records where the specified field is greater than or equal the supplied value. Valid fields are `last_modified_at`.
* `filter_lt` (object): If set, return records where the specified field is less than the supplied value. Valid fields are `last_modified_at`.
* `filter_lteq` (object): If set, return records where the specified field is less than or equal the supplied value. Valid fields are `last_modified_at`.


---

## Show Automation

```python
files_sdk.automation.find(id)
```

### Parameters

* `id` (int64): Required - Automation ID.


---

## List actions available for an Automation application

```python
files_sdk.automation.list_application_actions({
  "application_key": "application_key"
})
```

### Parameters

* `cursor` (string): Used for pagination.  When a list request has more records available, cursors are provided in the response headers `X-Files-Cursor-Next` and `X-Files-Cursor-Prev`.  Send one of those cursor value here to resume an existing list from the next available record.  Note: many of our SDKs have iterator methods that will automatically handle cursor-based pagination.
* `per_page` (int64): Number of records to show per page.  (Max: 10000, 1,000 or less is recommended).
* `application_key` (string): Required - Application key returned by the Automation applications list.


---

## List applications available in the Automation builder

```python
files_sdk.automation.list_applications()
```

### Parameters

* `cursor` (string): Used for pagination.  When a list request has more records available, cursors are provided in the response headers `X-Files-Cursor-Next` and `X-Files-Cursor-Prev`.  Send one of those cursor value here to resume an existing list from the next available record.  Note: many of our SDKs have iterator methods that will automatically handle cursor-based pagination.
* `per_page` (int64): Number of records to show per page.  (Max: 10000, 1,000 or less is recommended).


---

## Show the Automation v2 authoring schema and active node catalog

```python
files_sdk.automation.get_authoring_schema()
```


---

## Create Automation

```python
files_sdk.automation.create({
  "source": "example",
  "destinations": ["folder_a/file_a.txt", "folder_b/", "./relative-folder/"],
  "destination_replace_from": "example",
  "destination_replace_to": "example",
  "interval": "year",
  "path": "example",
  "schedule_id": 1,
  "shared_trigger_user_ids": [1],
  "shared_trigger_group_ids": [1],
  "shared_trigger_partner_ids": [1],
  "schedule_days_of_week": [0, 1, 3],
  "schedule_interval_minutes": 15,
  "schedule_times_of_day": ["7:30", "11:30"],
  "schedule_time_zone": "Eastern Time (US & Canada)",
  "holiday_region": "us_dc",
  "always_overwrite_size_matching_files": True,
  "always_serialize_jobs": True,
  "description": "example",
  "definition": {"schema_version": 1, "nodes": [{"id": "trigger", "type": "trigger_manual"}, {"id": "create_reports", "type": "create_folder", "config": {"destinations": ["reports/"]}}], "edges": [{"from": "trigger", "to": "create_reports"}]},
  "disabled": True,
  "exclude_pattern": "path/to/exclude/*",
  "import_urls": [{"name": "users.json", "url": "https://example.com/users", "method": "post", "headers": {"Content-Type": "application/json"}, "content": {"group": "support"}}],
  "flatten_destination_structure": True,
  "ignore_locked_folders": True,
  "legacy_folder_matching": False,
  "name": "example",
  "overwrite_files": True,
  "path_time_zone": "Eastern Time (US & Canada)",
  "retry_on_failure_interval_in_minutes": 60,
  "retry_on_failure_number_of_attempts": 10,
  "trigger": "daily",
  "trigger_actions": ["create"],
  "value": {"limit": "1"},
  "recurring_day": 25,
  "recurring_days": [1, 15],
  "automation": "create_folder",
  "workspace_id": 0
})
```

### Parameters

* `source` (string): Source path/glob.  See Automation docs for exact description, but this is used to filter for files in the `path` to find files to operate on. Supports globs, except on remote mounts.
* `destinations` (array(string)): A list of destination paths. Use a trailing slash for folder destinations and omit it for file destinations.
* `destination_replace_from` (string): If set, this string in the destination path will be replaced with the value in `destination_replace_to`.
* `destination_replace_to` (string): If set, this string will replace the value `destination_replace_from` in the destination filename. You can use special patterns here.
* `interval` (string): How often to run this automation? One of: `day`, `week`, `week_end`, `month`, `month_end`, `quarter`, `quarter_end`, `year`, `year_end`
* `path` (string): Path on which this Automation runs.  Supports globs, except on remote mounts.
* `sync_ids` (string): A list of sync IDs the automation is associated with. If sent as a string, it should be comma-delimited.
* `user_ids` (string): A list of user IDs the automation is associated with. If sent as a string, it should be comma-delimited.
* `group_ids` (string): A list of group IDs the automation is associated with. If sent as a string, it should be comma-delimited.
* `schedule_id` (int64): If trigger is `custom_schedule`, the reusable Schedule used instead of the automation's schedule fields.
* `shared_trigger_user_ids` (array(int64)): Users who can start this Shared Workflow.
* `shared_trigger_group_ids` (array(int64)): Groups whose members can start this Shared Workflow.
* `shared_trigger_partner_ids` (array(int64)): Partners whose users can start this Shared Workflow.
* `schedule_days_of_week` (array(int64)): If trigger is `custom_schedule` without `schedule_id`, a list of days of the week to run this automation. 0 is Sunday, 1 is Monday, etc.
* `schedule_interval_minutes` (int64): Run every N minutes (1–59, subject to the Site plan minimum). Use by itself with `custom_schedule`. For v2 Automations, set this field in the Scheduled trigger's definition.
* `schedule_times_of_day` (array(string)): Times of day to run in HH:MM format (24-hour). Required for `custom_schedule` without `schedule_id` or `schedule_interval_minutes`. For `daily` triggers, the default is midnight UTC.
* `schedule_time_zone` (string): Time zone for schedule fields. Optional for `custom_schedule` without `schedule_id` and for `daily`. If not set, times are interpreted as UTC.
* `holiday_region` (string): Skip automation on holidays in this region. Optional for `custom_schedule` without `schedule_id` and for `daily`.
* `always_overwrite_size_matching_files` (boolean): Ordinarily, files with identical size in the source and destination will be skipped from copy operations to prevent wasted transfer.  If this flag is `true` we will overwrite the destination file always.  Note that this may cause large amounts of wasted transfer usage.  This setting has no effect unless `overwrite_files` is also set to `true`.
* `always_serialize_jobs` (boolean): Ordinarily, we will allow automation runs to run in parallel for non-scheduled automations. If this flag is `true` we will force automation runs to be serialized (run one at a time, one after another). This can resolve some issues with race conditions on remote systems at the cost of some performance.
* `description` (string): Description for the this Automation.
* `definition` (object): Automation v2 graph definition.
* `disabled` (boolean): If true, this automation will not run.
* `exclude_pattern` (string): If set, this glob pattern will exclude files from the automation. Supports globs, except on remote mounts.
* `import_urls` (array(object)): List of URLs to be imported and names to be used.
* `flatten_destination_structure` (boolean): Normally copy and move automations that use globs will implicitly preserve the source folder structure in the destination.  If this flag is `true`, the source folder structure will be flattened in the destination.  This is useful for copying or moving files from multiple folders into a single destination folder.
* `ignore_locked_folders` (boolean): If true, the Lock Folders behavior will be disregarded for automated actions.
* `legacy_folder_matching` (boolean): DEPRECATED: If `true`, use the legacy behavior for this automation, where it can operate on folders in addition to just files.  This behavior no longer works and should not be used.
* `name` (string): Name for this automation.
* `overwrite_files` (boolean): If true, existing files will be overwritten with new files on Move/Copy automations.  Note: by default files will not be overwritten on Copy automations if they appear to be the same file size as the newly incoming file.  Use the `always_overwrite_size_matching_files` option in conjunction with `overwrite_files` to override this behavior and overwrite files no matter what.
* `path_time_zone` (string): Timezone to use when rendering timestamps in paths.
* `retry_on_failure_interval_in_minutes` (int64): If the Automation fails, retry at this interval (in minutes).  Acceptable values are 5 through 1440 (one day).  Set to null to disable.
* `retry_on_failure_number_of_attempts` (int64): If the Automation fails, retry at most this many times.  Maximum allowed value: 10.  Set to null to disable.
* `trigger` (string): How this automation is triggered to run.
* `trigger_actions` (array(string)): If trigger is `action`, this is the list of action types on which to trigger the automation. Valid actions are create, copy, move, archived_delete, update, read, destroy
* `value` (object): A Hash of attributes specific to the automation type.
* `recurring_day` (int64): If trigger type is `daily`, this specifies a day number to run in one of the supported intervals: `week`, `month`, `quarter`, `year`.
* `recurring_days` (array(int64)): If trigger type is `daily`, this specifies one or more day numbers to run in one of the supported intervals: `week`, `month`, `quarter`, `year`.
* `automation` (string): Required - Automation type
* `workspace_id` (int64): Workspace ID


---

## Upgrade a legacy Automation to Automation v2

```python
files_sdk.automation.upgrade(id)
```

### Parameters

* `id` (int64): Required - Automation ID.


---

## Manually Run Automation

```python
files_sdk.automation.manual_run(id, {
  "items": [{"file": "incoming/report.csv"}, {"data": {"customer": "Acme"}}]
})
```

### Parameters

* `id` (int64): Required - Automation ID.
* `items` (array(object)): Initial items for a v2 manual trigger. Each item contains exactly one `file` path or `data` object.


---

## Update Automation

```python
files_sdk.automation.update(id, {
  "source": "example",
  "destinations": ["folder_a/file_a.txt", "folder_b/", "./relative-folder/"],
  "destination_replace_from": "example",
  "destination_replace_to": "example",
  "interval": "year",
  "path": "example",
  "schedule_id": 1,
  "shared_trigger_user_ids": [1],
  "shared_trigger_group_ids": [1],
  "shared_trigger_partner_ids": [1],
  "schedule_days_of_week": [0, 1, 3],
  "schedule_interval_minutes": 15,
  "schedule_times_of_day": ["7:30", "11:30"],
  "schedule_time_zone": "Eastern Time (US & Canada)",
  "holiday_region": "us_dc",
  "always_overwrite_size_matching_files": True,
  "always_serialize_jobs": True,
  "description": "example",
  "definition": {"schema_version": 1, "nodes": [{"id": "trigger", "type": "trigger_manual"}, {"id": "create_reports", "type": "create_folder", "config": {"destinations": ["reports/"]}}], "edges": [{"from": "trigger", "to": "create_reports"}]},
  "disabled": True,
  "exclude_pattern": "path/to/exclude/*",
  "import_urls": [{"name": "users.json", "url": "https://example.com/users", "method": "post", "headers": {"Content-Type": "application/json"}, "content": {"group": "support"}}],
  "flatten_destination_structure": True,
  "ignore_locked_folders": True,
  "legacy_folder_matching": False,
  "name": "example",
  "overwrite_files": True,
  "path_time_zone": "Eastern Time (US & Canada)",
  "retry_on_failure_interval_in_minutes": 60,
  "retry_on_failure_number_of_attempts": 10,
  "trigger": "daily",
  "trigger_actions": ["create"],
  "value": {"limit": "1"},
  "recurring_day": 25,
  "recurring_days": [1, 15],
  "automation": "create_folder"
})
```

### Parameters

* `id` (int64): Required - Automation ID.
* `source` (string): Source path/glob.  See Automation docs for exact description, but this is used to filter for files in the `path` to find files to operate on. Supports globs, except on remote mounts.
* `destinations` (array(string)): A list of destination paths. Use a trailing slash for folder destinations and omit it for file destinations.
* `destination_replace_from` (string): If set, this string in the destination path will be replaced with the value in `destination_replace_to`.
* `destination_replace_to` (string): If set, this string will replace the value `destination_replace_from` in the destination filename. You can use special patterns here.
* `interval` (string): How often to run this automation? One of: `day`, `week`, `week_end`, `month`, `month_end`, `quarter`, `quarter_end`, `year`, `year_end`
* `path` (string): Path on which this Automation runs.  Supports globs, except on remote mounts.
* `sync_ids` (string): A list of sync IDs the automation is associated with. If sent as a string, it should be comma-delimited.
* `user_ids` (string): A list of user IDs the automation is associated with. If sent as a string, it should be comma-delimited.
* `group_ids` (string): A list of group IDs the automation is associated with. If sent as a string, it should be comma-delimited.
* `schedule_id` (int64): If trigger is `custom_schedule`, the reusable Schedule used instead of the automation's schedule fields.
* `shared_trigger_user_ids` (array(int64)): Users who can start this Shared Workflow.
* `shared_trigger_group_ids` (array(int64)): Groups whose members can start this Shared Workflow.
* `shared_trigger_partner_ids` (array(int64)): Partners whose users can start this Shared Workflow.
* `schedule_days_of_week` (array(int64)): If trigger is `custom_schedule` without `schedule_id`, a list of days of the week to run this automation. 0 is Sunday, 1 is Monday, etc.
* `schedule_interval_minutes` (int64): Run every N minutes (1–59, subject to the Site plan minimum). Use by itself with `custom_schedule`. For v2 Automations, set this field in the Scheduled trigger's definition.
* `schedule_times_of_day` (array(string)): Times of day to run in HH:MM format (24-hour). Required for `custom_schedule` without `schedule_id` or `schedule_interval_minutes`. For `daily` triggers, the default is midnight UTC.
* `schedule_time_zone` (string): Time zone for schedule fields. Optional for `custom_schedule` without `schedule_id` and for `daily`. If not set, times are interpreted as UTC.
* `holiday_region` (string): Skip automation on holidays in this region. Optional for `custom_schedule` without `schedule_id` and for `daily`.
* `always_overwrite_size_matching_files` (boolean): Ordinarily, files with identical size in the source and destination will be skipped from copy operations to prevent wasted transfer.  If this flag is `true` we will overwrite the destination file always.  Note that this may cause large amounts of wasted transfer usage.  This setting has no effect unless `overwrite_files` is also set to `true`.
* `always_serialize_jobs` (boolean): Ordinarily, we will allow automation runs to run in parallel for non-scheduled automations. If this flag is `true` we will force automation runs to be serialized (run one at a time, one after another). This can resolve some issues with race conditions on remote systems at the cost of some performance.
* `description` (string): Description for the this Automation.
* `definition` (object): Automation v2 graph definition.
* `disabled` (boolean): If true, this automation will not run.
* `exclude_pattern` (string): If set, this glob pattern will exclude files from the automation. Supports globs, except on remote mounts.
* `import_urls` (array(object)): List of URLs to be imported and names to be used.
* `flatten_destination_structure` (boolean): Normally copy and move automations that use globs will implicitly preserve the source folder structure in the destination.  If this flag is `true`, the source folder structure will be flattened in the destination.  This is useful for copying or moving files from multiple folders into a single destination folder.
* `ignore_locked_folders` (boolean): If true, the Lock Folders behavior will be disregarded for automated actions.
* `legacy_folder_matching` (boolean): DEPRECATED: If `true`, use the legacy behavior for this automation, where it can operate on folders in addition to just files.  This behavior no longer works and should not be used.
* `name` (string): Name for this automation.
* `overwrite_files` (boolean): If true, existing files will be overwritten with new files on Move/Copy automations.  Note: by default files will not be overwritten on Copy automations if they appear to be the same file size as the newly incoming file.  Use the `always_overwrite_size_matching_files` option in conjunction with `overwrite_files` to override this behavior and overwrite files no matter what.
* `path_time_zone` (string): Timezone to use when rendering timestamps in paths.
* `retry_on_failure_interval_in_minutes` (int64): If the Automation fails, retry at this interval (in minutes).  Acceptable values are 5 through 1440 (one day).  Set to null to disable.
* `retry_on_failure_number_of_attempts` (int64): If the Automation fails, retry at most this many times.  Maximum allowed value: 10.  Set to null to disable.
* `trigger` (string): How this automation is triggered to run.
* `trigger_actions` (array(string)): If trigger is `action`, this is the list of action types on which to trigger the automation. Valid actions are create, copy, move, archived_delete, update, read, destroy
* `value` (object): A Hash of attributes specific to the automation type.
* `recurring_day` (int64): If trigger type is `daily`, this specifies a day number to run in one of the supported intervals: `week`, `month`, `quarter`, `year`.
* `recurring_days` (array(int64)): If trigger type is `daily`, this specifies one or more day numbers to run in one of the supported intervals: `week`, `month`, `quarter`, `year`.
* `automation` (string): Automation type


---

## Delete Automation

```python
files_sdk.automation.delete(id)
```

### Parameters

* `id` (int64): Required - Automation ID.


---

## Upgrade a legacy Automation to Automation v2

```python
automation = files_sdk.automation.find(id)
automation.upgrade()
```

### Parameters

* `id` (int64): Required - Automation ID.


---

## Manually Run Automation

```python
automation = files_sdk.automation.find(id)
automation.manual_run({
  "items": [{"file": "incoming/report.csv"}, {"data": {"customer": "Acme"}}]
})
```

### Parameters

* `id` (int64): Required - Automation ID.
* `items` (array(object)): Initial items for a v2 manual trigger. Each item contains exactly one `file` path or `data` object.


---

## Update Automation

```python
automation = files_sdk.automation.find(id)
automation.update({
  "source": "example",
  "destinations": ["folder_a/file_a.txt", "folder_b/", "./relative-folder/"],
  "destination_replace_from": "example",
  "destination_replace_to": "example",
  "interval": "year",
  "path": "example",
  "schedule_id": 1,
  "shared_trigger_user_ids": [1],
  "shared_trigger_group_ids": [1],
  "shared_trigger_partner_ids": [1],
  "schedule_days_of_week": [0, 1, 3],
  "schedule_interval_minutes": 15,
  "schedule_times_of_day": ["7:30", "11:30"],
  "schedule_time_zone": "Eastern Time (US & Canada)",
  "holiday_region": "us_dc",
  "always_overwrite_size_matching_files": True,
  "always_serialize_jobs": True,
  "description": "example",
  "definition": {"schema_version": 1, "nodes": [{"id": "trigger", "type": "trigger_manual"}, {"id": "create_reports", "type": "create_folder", "config": {"destinations": ["reports/"]}}], "edges": [{"from": "trigger", "to": "create_reports"}]},
  "disabled": True,
  "exclude_pattern": "path/to/exclude/*",
  "import_urls": [{"name": "users.json", "url": "https://example.com/users", "method": "post", "headers": {"Content-Type": "application/json"}, "content": {"group": "support"}}],
  "flatten_destination_structure": True,
  "ignore_locked_folders": True,
  "legacy_folder_matching": False,
  "name": "example",
  "overwrite_files": True,
  "path_time_zone": "Eastern Time (US & Canada)",
  "retry_on_failure_interval_in_minutes": 60,
  "retry_on_failure_number_of_attempts": 10,
  "trigger": "daily",
  "trigger_actions": ["create"],
  "value": {"limit": "1"},
  "recurring_day": 25,
  "recurring_days": [1, 15],
  "automation": "create_folder"
})
```

### Parameters

* `id` (int64): Required - Automation ID.
* `source` (string): Source path/glob.  See Automation docs for exact description, but this is used to filter for files in the `path` to find files to operate on. Supports globs, except on remote mounts.
* `destinations` (array(string)): A list of destination paths. Use a trailing slash for folder destinations and omit it for file destinations.
* `destination_replace_from` (string): If set, this string in the destination path will be replaced with the value in `destination_replace_to`.
* `destination_replace_to` (string): If set, this string will replace the value `destination_replace_from` in the destination filename. You can use special patterns here.
* `interval` (string): How often to run this automation? One of: `day`, `week`, `week_end`, `month`, `month_end`, `quarter`, `quarter_end`, `year`, `year_end`
* `path` (string): Path on which this Automation runs.  Supports globs, except on remote mounts.
* `sync_ids` (string): A list of sync IDs the automation is associated with. If sent as a string, it should be comma-delimited.
* `user_ids` (string): A list of user IDs the automation is associated with. If sent as a string, it should be comma-delimited.
* `group_ids` (string): A list of group IDs the automation is associated with. If sent as a string, it should be comma-delimited.
* `schedule_id` (int64): If trigger is `custom_schedule`, the reusable Schedule used instead of the automation's schedule fields.
* `shared_trigger_user_ids` (array(int64)): Users who can start this Shared Workflow.
* `shared_trigger_group_ids` (array(int64)): Groups whose members can start this Shared Workflow.
* `shared_trigger_partner_ids` (array(int64)): Partners whose users can start this Shared Workflow.
* `schedule_days_of_week` (array(int64)): If trigger is `custom_schedule` without `schedule_id`, a list of days of the week to run this automation. 0 is Sunday, 1 is Monday, etc.
* `schedule_interval_minutes` (int64): Run every N minutes (1–59, subject to the Site plan minimum). Use by itself with `custom_schedule`. For v2 Automations, set this field in the Scheduled trigger's definition.
* `schedule_times_of_day` (array(string)): Times of day to run in HH:MM format (24-hour). Required for `custom_schedule` without `schedule_id` or `schedule_interval_minutes`. For `daily` triggers, the default is midnight UTC.
* `schedule_time_zone` (string): Time zone for schedule fields. Optional for `custom_schedule` without `schedule_id` and for `daily`. If not set, times are interpreted as UTC.
* `holiday_region` (string): Skip automation on holidays in this region. Optional for `custom_schedule` without `schedule_id` and for `daily`.
* `always_overwrite_size_matching_files` (boolean): Ordinarily, files with identical size in the source and destination will be skipped from copy operations to prevent wasted transfer.  If this flag is `true` we will overwrite the destination file always.  Note that this may cause large amounts of wasted transfer usage.  This setting has no effect unless `overwrite_files` is also set to `true`.
* `always_serialize_jobs` (boolean): Ordinarily, we will allow automation runs to run in parallel for non-scheduled automations. If this flag is `true` we will force automation runs to be serialized (run one at a time, one after another). This can resolve some issues with race conditions on remote systems at the cost of some performance.
* `description` (string): Description for the this Automation.
* `definition` (object): Automation v2 graph definition.
* `disabled` (boolean): If true, this automation will not run.
* `exclude_pattern` (string): If set, this glob pattern will exclude files from the automation. Supports globs, except on remote mounts.
* `import_urls` (array(object)): List of URLs to be imported and names to be used.
* `flatten_destination_structure` (boolean): Normally copy and move automations that use globs will implicitly preserve the source folder structure in the destination.  If this flag is `true`, the source folder structure will be flattened in the destination.  This is useful for copying or moving files from multiple folders into a single destination folder.
* `ignore_locked_folders` (boolean): If true, the Lock Folders behavior will be disregarded for automated actions.
* `legacy_folder_matching` (boolean): DEPRECATED: If `true`, use the legacy behavior for this automation, where it can operate on folders in addition to just files.  This behavior no longer works and should not be used.
* `name` (string): Name for this automation.
* `overwrite_files` (boolean): If true, existing files will be overwritten with new files on Move/Copy automations.  Note: by default files will not be overwritten on Copy automations if they appear to be the same file size as the newly incoming file.  Use the `always_overwrite_size_matching_files` option in conjunction with `overwrite_files` to override this behavior and overwrite files no matter what.
* `path_time_zone` (string): Timezone to use when rendering timestamps in paths.
* `retry_on_failure_interval_in_minutes` (int64): If the Automation fails, retry at this interval (in minutes).  Acceptable values are 5 through 1440 (one day).  Set to null to disable.
* `retry_on_failure_number_of_attempts` (int64): If the Automation fails, retry at most this many times.  Maximum allowed value: 10.  Set to null to disable.
* `trigger` (string): How this automation is triggered to run.
* `trigger_actions` (array(string)): If trigger is `action`, this is the list of action types on which to trigger the automation. Valid actions are create, copy, move, archived_delete, update, read, destroy
* `value` (object): A Hash of attributes specific to the automation type.
* `recurring_day` (int64): If trigger type is `daily`, this specifies a day number to run in one of the supported intervals: `week`, `month`, `quarter`, `year`.
* `recurring_days` (array(int64)): If trigger type is `daily`, this specifies one or more day numbers to run in one of the supported intervals: `week`, `month`, `quarter`, `year`.
* `automation` (string): Automation type


---

## Delete Automation

```python
automation = files_sdk.automation.find(id)
automation.delete()
```

### Parameters

* `id` (int64): Required - Automation ID.
