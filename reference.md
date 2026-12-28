# Reference

## RunsClient

<details><summary><code>client.runs.list_runs(...)</code></summary>

`GET /runs`

List runs

#### 🔌 Usage

```python
from getatlantic import Atlantic

client = Atlantic(
    api_key="YOUR_API_KEY",
)
client.runs.list_runs(
    organization_id="9e87fed6-5634-4f62-b06c-f71f2c14463f",
    cursor="9e87fed6-5634-4f62-b06c-f71f2c14463f",
    limit=8.08,
    outcome="merged,closed",
    except_outcome="cancelled,nothing_to_do",
    repository="repository",
    search="search",
)
```

**Parameters:**

- `organization_id` (required)
- `cursor`
- `limit`
- `outcome`
- `except_outcome`
- `repository`
- `search`

</details>

<details><summary><code>client.runs.start_run(...)</code></summary>

`POST /runs`

Start a run

#### 🔌 Usage

```python
from getatlantic import Atlantic

client = Atlantic(
    api_key="YOUR_API_KEY",
)
client.runs.start_run(
    organization_id="f0172d76-9293-450c-83a3-679ffc6bae6d",
    stream_id="f643fb0f-8df0-4115-b53d-90ab77ef1ace",
    task={
        "ref": "ENG-123",
        "title": "Apply the discount code to the checkout total",
        "detail": "detail"
    },
)
```

</details>

<details><summary><code>client.runs.get_run(...)</code></summary>

`GET /runs/{id}`

Get a run

#### 🔌 Usage

```python
from getatlantic import Atlantic

client = Atlantic(
    api_key="YOUR_API_KEY",
)
client.runs.get_run(
    id="9e87fed6-5634-4f62-b06c-f71f2c14463f",
)
```

**Parameters:**

- `id` (required)

</details>

<details><summary><code>client.runs.get_who_sees_run(...)</code></summary>

`GET /runs/{id}/access`

Get who sees a run

#### 🔌 Usage

```python
from getatlantic import Atlantic

client = Atlantic(
    api_key="YOUR_API_KEY",
)
client.runs.get_who_sees_run(
    id="9e87fed6-5634-4f62-b06c-f71f2c14463f",
)
```

**Parameters:**

- `id` (required)

</details>

<details><summary><code>client.runs.change_who_sees_run(...)</code></summary>

`PATCH /runs/{id}/access`

Change who sees a run

#### 🔌 Usage

```python
from getatlantic import Atlantic

client = Atlantic(
    api_key="YOUR_API_KEY",
)
client.runs.change_who_sees_run(
    id="9e87fed6-5634-4f62-b06c-f71f2c14463f",
)
```

**Parameters:**

- `id` (required)

</details>

<details><summary><code>client.runs.share_run(...)</code></summary>

`PUT /runs/{id}/access/grants`

Share a run

#### 🔌 Usage

```python
from getatlantic import Atlantic

client = Atlantic(
    api_key="YOUR_API_KEY",
)
client.runs.share_run(
    id="9e87fed6-5634-4f62-b06c-f71f2c14463f",
    grants=[
        {
            "principal_type": "user",
            "principal_id": "ebdf685e-db96-4a74-bee8-0961be0479ac",
            "access": "view"
        }
    ],
)
```

**Parameters:**

- `id` (required)

</details>

<details><summary><code>client.runs.cancel_run(...)</code></summary>

`POST /runs/{id}/cancel`

Cancel a run

#### 🔌 Usage

```python
from getatlantic import Atlantic

client = Atlantic(
    api_key="YOUR_API_KEY",
)
client.runs.cancel_run(
    id="9e87fed6-5634-4f62-b06c-f71f2c14463f",
)
```

**Parameters:**

- `id` (required)

</details>

<details><summary><code>client.runs.get_runs_code_changes(...)</code></summary>

`GET /runs/{id}/code-diffs`

Get a run's code changes

#### 🔌 Usage

```python
from getatlantic import Atlantic

client = Atlantic(
    api_key="YOUR_API_KEY",
)
client.runs.get_runs_code_changes(
    id="9e87fed6-5634-4f62-b06c-f71f2c14463f",
)
```

**Parameters:**

- `id` (required)

</details>

<details><summary><code>client.runs.get_sign_in_link_to_runs_preview(...)</code></summary>

`GET /runs/{id}/preview-access`

Get a sign-in link to a run's preview

#### 🔌 Usage

```python
from getatlantic import Atlantic

client = Atlantic(
    api_key="YOUR_API_KEY",
)
client.runs.get_sign_in_link_to_runs_preview(
    id="9e87fed6-5634-4f62-b06c-f71f2c14463f",
    return_="",
)
```

**Parameters:**

- `id` (required)
- `return_`

</details>

<details><summary><code>client.runs.list_runs_preview_share_links(...)</code></summary>

`GET /runs/{id}/preview-shares`

List a run's preview share links

#### 🔌 Usage

```python
from getatlantic import Atlantic

client = Atlantic(
    api_key="YOUR_API_KEY",
)
client.runs.list_runs_preview_share_links(
    id="9e87fed6-5634-4f62-b06c-f71f2c14463f",
)
```

**Parameters:**

- `id` (required)

</details>

<details><summary><code>client.runs.share_runs_preview(...)</code></summary>

`POST /runs/{id}/preview-shares`

Share a run's preview

#### 🔌 Usage

```python
from getatlantic import Atlantic

client = Atlantic(
    api_key="YOUR_API_KEY",
)
client.runs.share_runs_preview(
    id="9e87fed6-5634-4f62-b06c-f71f2c14463f",
)
```

**Parameters:**

- `id` (required)

</details>

<details><summary><code>client.runs.revoke_preview_share_link(...)</code></summary>

`DELETE /runs/{id}/preview-shares/{shareId}`

Revoke a preview share link

#### 🔌 Usage

```python
from getatlantic import Atlantic

client = Atlantic(
    api_key="YOUR_API_KEY",
)
client.runs.revoke_preview_share_link(
    id="9e87fed6-5634-4f62-b06c-f71f2c14463f",
    share_id="9e87fed6-5634-4f62-b06c-f71f2c14463f",
)
```

**Parameters:**

- `id` (required)
- `share_id` (required)

</details>

<details><summary><code>client.runs.get_runs_test_coverage(...)</code></summary>

`GET /runs/{id}/qa-coverage`

Get a run's test coverage

#### 🔌 Usage

```python
from getatlantic import Atlantic

client = Atlantic(
    api_key="YOUR_API_KEY",
)
client.runs.get_runs_test_coverage(
    id="9e87fed6-5634-4f62-b06c-f71f2c14463f",
)
```

**Parameters:**

- `id` (required)

</details>

<details><summary><code>client.runs.give_run_login_for_its_tests(...)</code></summary>

`POST /runs/{id}/qa-login`

Give a run a login for its tests

#### 🔌 Usage

```python
from getatlantic import Atlantic

client = Atlantic(
    api_key="YOUR_API_KEY",
)
client.runs.give_run_login_for_its_tests(
    id="9e87fed6-5634-4f62-b06c-f71f2c14463f",
    email="email",
    password="password",
)
```

**Parameters:**

- `id` (required)

</details>

<details><summary><code>client.runs.list_runs_test_recordings(...)</code></summary>

`GET /runs/{id}/qa/recordings`

List a run's test recordings

#### 🔌 Usage

```python
from getatlantic import Atlantic

client = Atlantic(
    api_key="YOUR_API_KEY",
)
client.runs.list_runs_test_recordings(
    id="9e87fed6-5634-4f62-b06c-f71f2c14463f",
)
```

**Parameters:**

- `id` (required)

</details>

<details><summary><code>client.runs.request_fixes_on_runs_pull_request(...)</code></summary>

`POST /runs/{id}/request-fixes`

Request fixes on a run's pull request

#### 🔌 Usage

```python
from getatlantic import Atlantic

client = Atlantic(
    api_key="YOUR_API_KEY",
)
client.runs.request_fixes_on_runs_pull_request(
    id="9e87fed6-5634-4f62-b06c-f71f2c14463f",
)
```

**Parameters:**

- `id` (required)

</details>

<details><summary><code>client.runs.run_finished_run_again(...)</code></summary>

`POST /runs/{id}/rerun`

Run a finished run again

#### 🔌 Usage

```python
from getatlantic import Atlantic

client = Atlantic(
    api_key="YOUR_API_KEY",
)
client.runs.run_finished_run_again(
    id="9e87fed6-5634-4f62-b06c-f71f2c14463f",
    stream_id="81bc5e22-8233-43d8-9e99-a02a4b036b03",
)
```

**Parameters:**

- `id` (required)

</details>

<details><summary><code>client.runs.get_runs_timeline(...)</code></summary>

`GET /runs/{id}/timeline`

Get a run's timeline

#### 🔌 Usage

```python
from getatlantic import Atlantic

client = Atlantic(
    api_key="YOUR_API_KEY",
)
client.runs.get_runs_timeline(
    id="9e87fed6-5634-4f62-b06c-f71f2c14463f",
)
```

**Parameters:**

- `id` (required)

</details>

<details><summary><code>client.runs.count_runs(...)</code></summary>

`GET /runs/counts`

Count runs

#### 🔌 Usage

```python
from getatlantic import Atlantic

client = Atlantic(
    api_key="YOUR_API_KEY",
)
client.runs.count_runs(
    organization_id="9e87fed6-5634-4f62-b06c-f71f2c14463f",
    repository="repository",
    search="search",
)
```

**Parameters:**

- `organization_id` (required)
- `repository`
- `search`

</details>

## SessionsClient

<details><summary><code>client.sessions.list_sessions(...)</code></summary>

`GET /sessions`

List sessions

#### 🔌 Usage

```python
from getatlantic import Atlantic

client = Atlantic(
    api_key="YOUR_API_KEY",
)
client.sessions.list_sessions(
    organization_id="9e87fed6-5634-4f62-b06c-f71f2c14463f",
    cursor="9e87fed6-5634-4f62-b06c-f71f2c14463f",
    limit=5.04,
)
```

**Parameters:**

- `organization_id` (required)
- `cursor`
- `limit`

</details>

<details><summary><code>client.sessions.start_session(...)</code></summary>

`POST /sessions`

Start a session

#### 🔌 Usage

```python
from getatlantic import Atlantic

client = Atlantic(
    api_key="YOUR_API_KEY",
)
client.sessions.start_session(
    organization_id="cff297ed-d079-4bad-9667-34578ef462db",
    prompt="prompt",
)
```

</details>

<details><summary><code>client.sessions.get_session(...)</code></summary>

`GET /sessions/{id}`

Get a session

#### 🔌 Usage

```python
from getatlantic import Atlantic

client = Atlantic(
    api_key="YOUR_API_KEY",
)
client.sessions.get_session(
    id="9e87fed6-5634-4f62-b06c-f71f2c14463f",
)
```

**Parameters:**

- `id` (required)

</details>

<details><summary><code>client.sessions.change_session(...)</code></summary>

`PATCH /sessions/{id}`

Change a session

#### 🔌 Usage

```python
from getatlantic import Atlantic

client = Atlantic(
    api_key="YOUR_API_KEY",
)
client.sessions.change_session(
    id="9e87fed6-5634-4f62-b06c-f71f2c14463f",
)
```

**Parameters:**

- `id` (required)

</details>

<details><summary><code>client.sessions.get_who_sees_session(...)</code></summary>

`GET /sessions/{id}/access`

Get who sees a session

#### 🔌 Usage

```python
from getatlantic import Atlantic

client = Atlantic(
    api_key="YOUR_API_KEY",
)
client.sessions.get_who_sees_session(
    id="9e87fed6-5634-4f62-b06c-f71f2c14463f",
)
```

**Parameters:**

- `id` (required)

</details>

<details><summary><code>client.sessions.change_who_sees_session(...)</code></summary>

`PATCH /sessions/{id}/access`

Change who sees a session

#### 🔌 Usage

```python
from getatlantic import Atlantic

client = Atlantic(
    api_key="YOUR_API_KEY",
)
client.sessions.change_who_sees_session(
    id="9e87fed6-5634-4f62-b06c-f71f2c14463f",
)
```

**Parameters:**

- `id` (required)

</details>

<details><summary><code>client.sessions.share_session(...)</code></summary>

`PUT /sessions/{id}/access/grants`

Share a session

#### 🔌 Usage

```python
from getatlantic import Atlantic

client = Atlantic(
    api_key="YOUR_API_KEY",
)
client.sessions.share_session(
    id="9e87fed6-5634-4f62-b06c-f71f2c14463f",
    grants=[
        {
            "principal_type": "user",
            "principal_id": "ebdf685e-db96-4a74-bee8-0961be0479ac",
            "access": "view"
        }
    ],
)
```

**Parameters:**

- `id` (required)

</details>

<details><summary><code>client.sessions.approve_or_decline_proposed_change(...)</code></summary>

`POST /sessions/{id}/approvals/{eventId}`

Approve or decline a proposed change

#### 🔌 Usage

```python
from getatlantic import Atlantic

client = Atlantic(
    api_key="YOUR_API_KEY",
)
client.sessions.approve_or_decline_proposed_change(
    id="9e87fed6-5634-4f62-b06c-f71f2c14463f",
    event_id="9e87fed6-5634-4f62-b06c-f71f2c14463f",
    decision="approve",
)
```

**Parameters:**

- `id` (required)
- `event_id` (required)

</details>

<details><summary><code>client.sessions.get_download_link_for_file(...)</code></summary>

`GET /sessions/{id}/attachments/{attachmentId}/link`

Get a download link for a file

#### 🔌 Usage

```python
from getatlantic import Atlantic

client = Atlantic(
    api_key="YOUR_API_KEY",
)
client.sessions.get_download_link_for_file(
    id="9e87fed6-5634-4f62-b06c-f71f2c14463f",
    attachment_id="9e87fed6-5634-4f62-b06c-f71f2c14463f",
)
```

**Parameters:**

- `id` (required)
- `attachment_id` (required)

</details>

<details><summary><code>client.sessions.follow_agents_answer(...)</code></summary>

`GET /sessions/{id}/live`

Follow the agent’s answer

#### 🔌 Usage

```python
from getatlantic import Atlantic

client = Atlantic(
    api_key="YOUR_API_KEY",
)
response = client.sessions.follow_agents_answer(
    id="9e87fed6-5634-4f62-b06c-f71f2c14463f",
)
for chunk in response:
    print(chunk)
```

**Parameters:**

- `id` (required)

</details>

<details><summary><code>client.sessions.send_message(...)</code></summary>

`POST /sessions/{id}/messages`

Send a message

#### 🔌 Usage

```python
from getatlantic import Atlantic

client = Atlantic(
    api_key="YOUR_API_KEY",
)
client.sessions.send_message(
    id="9e87fed6-5634-4f62-b06c-f71f2c14463f",
    body="body",
)
```

**Parameters:**

- `id` (required)

</details>

<details><summary><code>client.sessions.stop_agent(...)</code></summary>

`POST /sessions/{id}/stop`

Stop the agent

#### 🔌 Usage

```python
from getatlantic import Atlantic

client = Atlantic(
    api_key="YOUR_API_KEY",
)
client.sessions.stop_agent(
    id="9e87fed6-5634-4f62-b06c-f71f2c14463f",
)
```

**Parameters:**

- `id` (required)

</details>

<details><summary><code>client.sessions.upload_image_for_message(...)</code></summary>

`POST /sessions/attachments`

Upload an image for a message

#### 🔌 Usage

```python
from getatlantic import Atlantic

client = Atlantic(
    api_key="YOUR_API_KEY",
)
client.sessions.upload_image_for_message(
    organization_id="9e87fed6-5634-4f62-b06c-f71f2c14463f",
    file="file",
)
```

**Parameters:**

- `organization_id` (required)

</details>

<details><summary><code>client.sessions.finish_uploading_file(...)</code></summary>

`POST /sessions/attachments/{attachmentId}/complete`

Finish uploading a file

#### 🔌 Usage

```python
from getatlantic import Atlantic

client = Atlantic(
    api_key="YOUR_API_KEY",
)
client.sessions.finish_uploading_file(
    attachment_id="9e87fed6-5634-4f62-b06c-f71f2c14463f",
    organization_id="9e87fed6-5634-4f62-b06c-f71f2c14463f",
)
```

**Parameters:**

- `attachment_id` (required)
- `organization_id` (required)

</details>

<details><summary><code>client.sessions.start_uploading_file(...)</code></summary>

`POST /sessions/attachments/uploads`

Start uploading a file

#### 🔌 Usage

```python
from getatlantic import Atlantic

client = Atlantic(
    api_key="YOUR_API_KEY",
)
client.sessions.start_uploading_file(
    organization_id="3065843a-ead4-4cbe-924c-c8ebbaaf55ee",
    name="name",
    bytes=475960395.89,
)
```

</details>

## RulesClient

<details><summary><code>client.rules.list_rules(...)</code></summary>

`GET /rules`

List rules

#### 🔌 Usage

```python
from getatlantic import Atlantic

client = Atlantic(
    api_key="YOUR_API_KEY",
)
client.rules.list_rules(
    organization_id="9e87fed6-5634-4f62-b06c-f71f2c14463f",
)
```

**Parameters:**

- `organization_id` (required)

</details>

<details><summary><code>client.rules.create_rule(...)</code></summary>

`POST /rules`

Create a rule

#### 🔌 Usage

```python
from getatlantic import Atlantic

client = Atlantic(
    api_key="YOUR_API_KEY",
)
client.rules.create_rule(
    name="name",
    organization_id="5f95a2c8-abdb-4343-afb8-945458463acf",
)
```

</details>

<details><summary><code>client.rules.update_rule(...)</code></summary>

`PATCH /rules/{id}`

Update a rule

#### 🔌 Usage

```python
from getatlantic import Atlantic

client = Atlantic(
    api_key="YOUR_API_KEY",
)
client.rules.update_rule(
    id="9e87fed6-5634-4f62-b06c-f71f2c14463f",
    organization_id="5f95a2c8-abdb-4343-afb8-945458463acf",
)
```

**Parameters:**

- `id` (required)

</details>

<details><summary><code>client.rules.delete_rule(...)</code></summary>

`DELETE /rules/{id}`

Delete a rule

#### 🔌 Usage

```python
from getatlantic import Atlantic

client = Atlantic(
    api_key="YOUR_API_KEY",
)
client.rules.delete_rule(
    id="9e87fed6-5634-4f62-b06c-f71f2c14463f",
    organization_id="9e87fed6-5634-4f62-b06c-f71f2c14463f",
)
```

**Parameters:**

- `id` (required)
- `organization_id` (required)

</details>

## SkillsClient

<details><summary><code>client.skills.list_skills(...)</code></summary>

`GET /skills`

List skills

#### 🔌 Usage

```python
from getatlantic import Atlantic

client = Atlantic(
    api_key="YOUR_API_KEY",
)
client.skills.list_skills(
    organization_id="9e87fed6-5634-4f62-b06c-f71f2c14463f",
)
```

**Parameters:**

- `organization_id` (required)

</details>

<details><summary><code>client.skills.create_skill(...)</code></summary>

`POST /skills`

Create a skill

#### 🔌 Usage

```python
from getatlantic import Atlantic

client = Atlantic(
    api_key="YOUR_API_KEY",
)
client.skills.create_skill(
    metadata={
        "tags": [
            "tags"
        ],
        "requirements": [
            "repository"
        ],
        "sources": [
            {
                "name": "Writing good commit messages",
                "url": "https://example.com/guides/commit-messages",
                "license": "CC-BY-4.0"
            }
        ]
    },
    content="content",
    organization_id="78805e1a-c00c-4051-bc3c-0a93c4a3b2c5",
)
```

</details>

<details><summary><code>client.skills.get_skill(...)</code></summary>

`GET /skills/{id}`

Get a skill

#### 🔌 Usage

```python
from getatlantic import Atlantic

client = Atlantic(
    api_key="YOUR_API_KEY",
)
client.skills.get_skill(
    id="9e87fed6-5634-4f62-b06c-f71f2c14463f",
    organization_id="9e87fed6-5634-4f62-b06c-f71f2c14463f",
)
```

**Parameters:**

- `id` (required)
- `organization_id` (required)

</details>

<details><summary><code>client.skills.install_skill(...)</code></summary>

`POST /skills/{id}/install`

Install a skill

#### 🔌 Usage

```python
from getatlantic import Atlantic

client = Atlantic(
    api_key="YOUR_API_KEY",
)
client.skills.install_skill(
    id="9e87fed6-5634-4f62-b06c-f71f2c14463f",
    organization_id="78805e1a-c00c-4051-bc3c-0a93c4a3b2c5",
)
```

**Parameters:**

- `id` (required)

</details>

<details><summary><code>client.skills.enable_or_pause_installed_skill(...)</code></summary>

`PATCH /skills/{id}/installation`

Enable or pause an installed skill

#### 🔌 Usage

```python
from getatlantic import Atlantic

client = Atlantic(
    api_key="YOUR_API_KEY",
)
client.skills.enable_or_pause_installed_skill(
    id="9e87fed6-5634-4f62-b06c-f71f2c14463f",
    organization_id="78805e1a-c00c-4051-bc3c-0a93c4a3b2c5",
    enabled=False,
)
```

**Parameters:**

- `id` (required)

</details>

<details><summary><code>client.skills.add_version_to_skill(...)</code></summary>

`POST /skills/{id}/versions`

Add a version to a skill

#### 🔌 Usage

```python
from getatlantic import Atlantic

client = Atlantic(
    api_key="YOUR_API_KEY",
)
client.skills.add_version_to_skill(
    id="9e87fed6-5634-4f62-b06c-f71f2c14463f",
    metadata={
        "tags": [
            "tags"
        ],
        "requirements": [
            "repository"
        ],
        "sources": [
            {
                "name": "Writing good commit messages",
                "url": "https://example.com/guides/commit-messages",
                "license": "CC-BY-4.0"
            }
        ]
    },
    content="content",
    organization_id="78805e1a-c00c-4051-bc3c-0a93c4a3b2c5",
)
```

**Parameters:**

- `id` (required)

</details>

<details><summary><code>client.skills.import_skill_md_file(...)</code></summary>

`POST /skills/import`

Import a SKILL.md file

#### 🔌 Usage

```python
from getatlantic import Atlantic

client = Atlantic(
    api_key="YOUR_API_KEY",
)
client.skills.import_skill_md_file(
    metadata={
        "tags": [
            "tags"
        ],
        "requirements": [
            "repository"
        ],
        "sources": [
            {
                "name": "Writing good commit messages",
                "url": "https://example.com/guides/commit-messages",
                "license": "CC-BY-4.0"
            }
        ]
    },
    organization_id="78805e1a-c00c-4051-bc3c-0a93c4a3b2c5",
)
```

</details>

## WikiClient

<details><summary><code>client.wiki.list_wiki_entries(...)</code></summary>

`GET /wiki`

List wiki entries

#### 🔌 Usage

```python
from getatlantic import Atlantic
from getatlantic.types import ListWikiEntriesRequestSort, ListWikiEntriesRequestDirection, ListWikiEntriesRequestScope, ListWikiEntriesRequestKind, ListWikiEntriesRequestSource, ListWikiEntriesRequestStatus

client = Atlantic(
    api_key="YOUR_API_KEY",
)
client.wiki.list_wiki_entries(
    organization_id="9e87fed6-5634-4f62-b06c-f71f2c14463f",
    page=1,
    limit=25,
    sort="recently_applied",
    direction="asc",
    search="search",
    repository="repository",
    scope="repository",
    kind="context_fact",
    source="github",
    status="active",
    run_id="9e87fed6-5634-4f62-b06c-f71f2c14463f",
    ids=[
        "9e87fed6-5634-4f62-b06c-f71f2c14463f"
    ],
    min_confidence=0.41,
)
```

**Parameters:**

- `organization_id` (required)
- `page`
- `limit`
- `sort`
- `direction`
- `search`
- `repository`
- `scope`
- `kind`
- `source`
- `status`
- `run_id`
- `ids`
- `min_confidence`

</details>

<details><summary><code>client.wiki.get_wiki_entry(...)</code></summary>

`GET /wiki/{id}`

Get a wiki entry

#### 🔌 Usage

```python
from getatlantic import Atlantic

client = Atlantic(
    api_key="YOUR_API_KEY",
)
client.wiki.get_wiki_entry(
    id="9e87fed6-5634-4f62-b06c-f71f2c14463f",
    organization_id="9e87fed6-5634-4f62-b06c-f71f2c14463f",
    receipt_page=1,
    receipt_limit=25,
    application_page=1,
    application_limit=25,
)
```

**Parameters:**

- `id` (required)
- `organization_id` (required)
- `receipt_page`
- `receipt_limit`
- `application_page`
- `application_limit`

</details>

<details><summary><code>client.wiki.delete_wiki_entry(...)</code></summary>

`DELETE /wiki/{id}`

Delete a wiki entry

#### 🔌 Usage

```python
from getatlantic import Atlantic

client = Atlantic(
    api_key="YOUR_API_KEY",
)
client.wiki.delete_wiki_entry(
    id="9e87fed6-5634-4f62-b06c-f71f2c14463f",
    organization_id="9e87fed6-5634-4f62-b06c-f71f2c14463f",
    confirmation="DELETE",
)
```

**Parameters:**

- `id` (required)
- `organization_id` (required)

</details>

<details><summary><code>client.wiki.correct_wiki_entry(...)</code></summary>

`POST /wiki/{id}/correct`

Correct a wiki entry

#### 🔌 Usage

```python
from getatlantic import Atlantic

client = Atlantic(
    api_key="YOUR_API_KEY",
)
client.wiki.correct_wiki_entry(
    id="9e87fed6-5634-4f62-b06c-f71f2c14463f",
    organization_id="094c5bfc-cf8b-4142-9e38-62c7123ed71b",
    canonical_text="canonicalText",
    rationale="rationale",
)
```

**Parameters:**

- `id` (required)

</details>

<details><summary><code>client.wiki.deactivate_wiki_entry(...)</code></summary>

`POST /wiki/{id}/deactivate`

Deactivate a wiki entry

#### 🔌 Usage

```python
from getatlantic import Atlantic

client = Atlantic(
    api_key="YOUR_API_KEY",
)
client.wiki.deactivate_wiki_entry(
    id="9e87fed6-5634-4f62-b06c-f71f2c14463f",
    organization_id="094c5bfc-cf8b-4142-9e38-62c7123ed71b",
)
```

**Parameters:**

- `id` (required)

</details>

<details><summary><code>client.wiki.apply_wiki_entry_to_every_repository(...)</code></summary>

`POST /wiki/{id}/promote`

Apply a wiki entry to every repository

#### 🔌 Usage

```python
from getatlantic import Atlantic

client = Atlantic(
    api_key="YOUR_API_KEY",
)
client.wiki.apply_wiki_entry_to_every_repository(
    id="9e87fed6-5634-4f62-b06c-f71f2c14463f",
    organization_id="094c5bfc-cf8b-4142-9e38-62c7123ed71b",
    rationale="rationale",
)
```

**Parameters:**

- `id` (required)

</details>

<details><summary><code>client.wiki.list_repository_wikis(...)</code></summary>

`GET /wiki/repositories`

List repository wikis

#### 🔌 Usage

```python
from getatlantic import Atlantic

client = Atlantic(
    api_key="YOUR_API_KEY",
)
client.wiki.list_repository_wikis(
    organization_id="9e87fed6-5634-4f62-b06c-f71f2c14463f",
    include_hidden=False,
    refresh=False,
)
```

**Parameters:**

- `organization_id` (required)
- `include_hidden`
- `refresh`

</details>

<details><summary><code>client.wiki.get_repository_wiki(...)</code></summary>

`GET /wiki/repositories/{id}`

Get a repository wiki

#### 🔌 Usage

```python
from getatlantic import Atlantic

client = Atlantic(
    api_key="YOUR_API_KEY",
)
client.wiki.get_repository_wiki(
    id="9e87fed6-5634-4f62-b06c-f71f2c14463f",
    organization_id="9e87fed6-5634-4f62-b06c-f71f2c14463f",
)
```

**Parameters:**

- `id` (required)
- `organization_id` (required)

</details>

<details><summary><code>client.wiki.generate_repository_wiki(...)</code></summary>

`POST /wiki/repositories/generate`

Generate a repository wiki

#### 🔌 Usage

```python
from getatlantic import Atlantic

client = Atlantic(
    api_key="YOUR_API_KEY",
)
client.wiki.generate_repository_wiki(
    organization_id="26760b72-ab32-40ef-bbb2-65de3b5a8a5d",
    repository="AUPeQNgm4/_B.JvQM1",
)
```

</details>

## OrganizationsClient

<details><summary><code>client.organizations.list_organizations(...)</code></summary>

`GET /organizations`

List organizations

#### 🔌 Usage

```python
from getatlantic import Atlantic

client = Atlantic(
    api_key="YOUR_API_KEY",
)
client.organizations.list_organizations()
```

</details>

## RepositoriesClient

<details><summary><code>client.repositories.list_repositories(...)</code></summary>

`GET /github/repos`

List repositories

#### 🔌 Usage

```python
from getatlantic import Atlantic

client = Atlantic(
    api_key="YOUR_API_KEY",
)
client.repositories.list_repositories(
    organization_id="9e87fed6-5634-4f62-b06c-f71f2c14463f",
    refresh=False,
)
```

**Parameters:**

- `organization_id` (required)
- `refresh`

</details>

## HealthClient

<details><summary><code>client.health.check_that_api_is_up(...)</code></summary>

`GET /health`

Check that the API is up

#### 🔌 Usage

```python
from getatlantic import Atlantic

client = Atlantic()
client.health.check_that_api_is_up()
```

</details>
