# AutomationRun

## Example AutomationRun Object

The API sends each `AutomationRun` record as JSON, such as:

```json
{
  "id": 1,
  "completed_at": "2000-01-01T01:00:00Z",
  "created_at": "2000-01-01T01:00:00Z",
  "status": "success",
  "automation_id": 1,
  "automation_version_id": 1,
  "version": 1,
  "workspace_id": 1,
  "initiating_user_id": 1,
  "initiating_interface": "example",
  "cancel_requested_at": "2000-01-01T01:00:00Z",
  "retry_at": "2000-01-01T01:00:00Z",
  "retried_at": "2000-01-01T01:00:00Z",
  "retried_in_run_id": 1,
  "retry_of_run_id": 1,
  "rerun_of_run_id": 1,
  "rerun_from_node_id": "example",
  "runtime": 1.0,
  "successful_operations": 1,
  "failed_operations": 1,
  "definition": "example",
  "application_actions": "example",
  "node_states": "example",
  "execution_nodes": [
    {
      "node_id": "example",
      "node_type": "example",
      "status": "example",
      "run_stage": "example",
      "reused": true,
      "successful_operations": 1,
      "failed_operations": 1,
      "started_at": "2000-01-01T01:00:00Z",
      "completed_at": "2000-01-01T01:00:00Z",
      "duration_ms": 1,
      "inputs": [
        "example"
      ],
      "outputs": "example",
      "input_items": "example",
      "output_items": "example",
      "item_refs": [
        "example"
      ],
      "item_values": [
        "example"
      ]
    }
  ],
  "journal_url": "example",
  "status_messages_url": "https://www.example.com/log_file.txt"
}
```

* `id` (int64): ID.
* `completed_at` (date-time): Automation run completion/failure date/time.
* `created_at` (date-time): Automation run start date/time.
* `status` (string): The status of the AutomationRun. One of `queued`, `running`, `success`, `partial_failure`, `failure`, `skipped`, or `canceled`.
* `automation_id` (int64): ID of the associated Automation.
* `automation_version_id` (int64): ID of the immutable Automation version pinned by this run.
* `version` (int64): Pinned Automation v2 definition version.
* `workspace_id` (int64): Workspace ID.
* `initiating_user_id` (int64): User who initiated a Shared Workflow run.
* `initiating_interface` (string): Interface from which the Shared Workflow was started.
* `cancel_requested_at` (date-time): Date/time at which cancellation was requested.
* `retry_at` (date-time): If set, this automation will be retried at this date/time due to `failure` or `partial_failure`.
* `retried_at` (date-time): If set, this Automation run was retried due to `failure` or `partial_failure`.
* `retried_in_run_id` (int64): ID of the run that is or will be retrying this run.
* `retry_of_run_id` (int64): ID of the original run that this run is retrying.
* `rerun_of_run_id` (int64): ID of the run whose persisted node outputs this run reused.
* `rerun_from_node_id` (string): Node at which this run resumed execution.
* `runtime` (double): Automation run runtime.
* `successful_operations` (int64): Count of successful operations.
* `failed_operations` (int64): Count of failed operations.
* `definition` (object): Automation definition snapshot pinned by this run. For performance reasons, this is not provided when listing Automation runs.
* `application_actions` (object): Normalized application action metadata keyed by pinned action fingerprint.
* `node_states` (object): Status and execution stage for each node in this run. For performance reasons, this is not provided when listing Automation runs.
* `execution_nodes` (array(object)): Execution status, timing, and bounded output summaries for each node. For performance reasons, this is not provided when listing Automation runs.
* `journal_url` (string): Link to the run journal artifact.
* `status_messages_url` (string): Link to status messages log file.

The functions below use the module's settings. Each is also a method of a client's
`client.automation_run` resource, such as
`client.automation_run.list(...)`,
which uses that client's configuration instead.


---

## List Automation Runs

```python
files_sdk.automation_run.list({
  "user_id": 1,
  "automation_id": 1
})
```

### Parameters

* `user_id` (int64): User ID.  Provide a value of `0` to operate the current session's user.
* `cursor` (string): Used for pagination.  When a list request has more records available, cursors are provided in the response headers `X-Files-Cursor-Next` and `X-Files-Cursor-Prev`.  Send one of those cursor value here to resume an existing list from the next available record.  Note: many of our SDKs have iterator methods that will automatically handle cursor-based pagination.
* `per_page` (int64): Number of records to show per page.  (Max: 10000, 1,000 or less is recommended).
* `sort_by` (object): If set, sort records by the specified field in either `asc` or `desc` direction. Valid fields are `automation_id`, `created_at` or `status`.
* `filter` (object): If set, return records where the specified field is equal to the supplied value. Valid fields are `status`, `workspace_id` or `automation_id`. Valid field combinations are `[ workspace_id, status ]`, `[ automation_id, status ]`, `[ workspace_id, automation_id ]` or `[ workspace_id, automation_id, status ]`.
* `automation_id` (int64): Required - ID of the associated Automation.


---

## Show Automation Run

```python
files_sdk.automation_run.find(id)
```

### Parameters

* `id` (int64): Required - Automation Run ID.


---

## Show Automation Run Node

```python
files_sdk.automation_run.find_node(id, {
  "node_id": "node_id"
})
```

### Parameters

* `id` (int64): Required - Automation Run ID.
* `node_id` (string): Required - Node ID from the pinned Automation definition.


---

## Re-run Automation from Node

```python
files_sdk.automation_run.rerun(id, {
  "node_id": "node_id"
})
```

### Parameters

* `id` (int64): Required - Automation Run ID.
* `node_id` (string): Required - Node ID at which execution should resume.


---

## Cancel Automation Run

```python
files_sdk.automation_run.cancel(id)
```

### Parameters

* `id` (int64): Required - Automation Run ID.


---

## Re-run Automation from Node

```python
automation_run = files_sdk.automation_run.find(id)
automation_run.rerun({
  "node_id": "node_id"
})
```

### Parameters

* `id` (int64): Required - Automation Run ID.
* `node_id` (string): Required - Node ID at which execution should resume.


---

## Cancel Automation Run

```python
automation_run = files_sdk.automation_run.find(id)
automation_run.cancel()
```

### Parameters

* `id` (int64): Required - Automation Run ID.
