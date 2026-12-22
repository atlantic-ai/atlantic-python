# Atlantic Python SDK 0.1.0<a id="atlantic-python-sdk-010"></a>

Welcome to the Atlantic SDK documentation. This guide will help you get started with integrating and using the Atlantic SDK in your project.

## Versions<a id="versions"></a>

- SDK version: `0.1.0`
- Homepage: [https://docs.getatlantic.ai](https://docs.getatlantic.ai)

## About the API<a id="about-the-api"></a>

The Atlantic Factory API starts runs and follows them to a reviewed pull request, talks to the agent in sessions, and manages the rules, skills and wiki an organization's runs work with.

## Authentication<a id="authentication"></a>

Send your API key in the `Authorization` header, after the word `ApiKey`:

```
Authorization: ApiKey <your key>
```

Atlantic issues API keys for an organization. A key acts as the organization's owner, on the routes in this reference only: any other route answers `403`. Most routes take the organization's id as `organizationId`; `GET /organizations` lists the organizations a key can act in.

## Errors<a id="errors"></a>

An error is JSON with `statusCode`, `message` and `error`. `400`: the request did not validate (`message` lists every problem; fields a route does not take are refused too). `401`: the key is missing, revoked or expired. `403`: the route is not open to API keys. `404`: the resource does not exist or belongs to another organization. `429`: too many requests; wait and retry.

## Table of Contents<a id="table-of-contents"></a>

- [Setup & Configuration](#setup--configuration)
  - [Supported Language Versions](#supported-language-versions)
  - [Installation](#installation)
- [Authentication](#authentication)
  - [API Key Authentication](#api-key-authentication)
- [Setting a Custom Timeout](#setting-a-custom-timeout)
- [Sample Usage](#sample-usage)
- [Services](#services)
- [Models](#models)

# Setup & Configuration<a id="setup--configuration"></a>

## Supported Language Versions<a id="supported-language-versions"></a>

This SDK is compatible with the following versions: `Python >= 3.9`

## Installation<a id="installation"></a>

To get started with the SDK, we recommend installing using `pip`:

```bash
pip install getatlantic
```

If you are using Python 3, you can use `pip3` instead:

```bash
pip3 install getatlantic
```

## Disabling Redirects<a id="disabling-redirects"></a>

By default, the SDK follows HTTP redirects (3xx responses) automatically. Pass
`follow_redirects=False` to get the redirect response back as-is instead:

```python
client = Atlantic(follow_redirects=False)
```

This can also be changed later with `client.set_follow_redirects(False)`.

## Logging<a id="logging"></a>

The SDK is silent by default. Pass a standard library `logging.Logger` as `logger` to log
every outgoing request and its response (method, URL, status, and duration):

```python
import logging

logger = logging.getLogger("Atlantic")
logger.setLevel(logging.INFO)
logger.addHandler(logging.StreamHandler())

client = Atlantic(logger=logger)
```

This can also be changed later with `client.set_logging(logger)`.

`Authorization` and `Cookie` header values are always redacted in logged output, regardless
of the logger's own configuration.

## Authentication<a id="authentication"></a>

### API Key Authentication<a id="api-key-authentication"></a>

The Atlantic API uses API keys as a form of authentication. An API key is a unique identifier used to authenticate a user, developer, or a program that is calling the API.

#### Setting the API key<a id="setting-the-api-key"></a>

When you initialize the SDK, you can set the API key as follows:

```py
Atlantic(
    api_key="YOUR_API_KEY",
    timeout=10
)
```

If you need to set or update the API key after initializing the SDK, you can use:

```py
sdk.set_api_key("YOUR_API_KEY")
```

## Setting a Custom Timeout<a id="setting-a-custom-timeout"></a>

You can set a custom timeout for the SDK's HTTP requests as follows:

```py
from getatlantic import Atlantic

sdk = Atlantic(timeout=10)
```

# Sample Usage<a id="sample-usage"></a>

Below is a comprehensive example demonstrating how to authenticate and call a simple endpoint:

```py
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

# Async Usage<a id="async-usage"></a>

The SDK includes an Async Client for making asynchronous API requests. This is useful for applications that need non-blocking operations, like web servers or apps with a graphical user interface.

```py
import asyncio

from getatlantic import AsyncAtlantic

client = AsyncAtlantic(
    api_key="YOUR_API_KEY",
)


async def main() -> None:
    await client.runs.start_run(
        organization_id="f0172d76-9293-450c-83a3-679ffc6bae6d",
        stream_id="f643fb0f-8df0-4115-b53d-90ab77ef1ace",
        task={
            "ref": "ENG-123",
            "title": "Apply the discount code to the checkout total",
            "detail": "detail"
        },
    )


asyncio.run(main())
```

## Services<a id="services"></a>

The SDK provides various services to interact with the API.

<details> 
<summary>Below is a list of all available services:</summary>

| Name          |
| :------------ |
| runs          |
| sessions      |
| rules         |
| skills        |
| wiki          |
| organizations |
| repositories  |
| health        |

</details>

## Models<a id="models"></a>

The SDK includes several models that represent the data structures used in API requests and responses. These models help in organizing and managing the data efficiently.

<details> 
<summary>Below is a list of all available models:</summary>

| Name                             | Description |
| :------------------------------- | :---------- |
| RunListItem                      |             |
| StartRunDto                      |             |
| Run                              |             |
| RunDetail                        |             |
| WorkAccess                       |             |
| UpdateFactoryWorkAccessDto       |             |
| ReplaceFactoryWorkGrantsDto      |             |
| RunFileDiff                      |             |
| PreviewAccess                    |             |
| PreviewShare                     |             |
| PreviewShareRevoked              |             |
| RunQaCoverage                    |             |
| SubmitQaLoginDto                 |             |
| QaLoginReceipt                   |             |
| RunRecordings                    |             |
| RequestFixesDto                  |             |
| RerunRunDto                      |             |
| RunTimelineEvent                 |             |
| RunCounts                        |             |
| SessionSummary                   |             |
| StartFactorySessionDto           |             |
| Session                          |             |
| UpdateFactorySessionDto          |             |
| DecideFactorySessionApprovalDto  |             |
| SessionAttachmentLink            |             |
| SendFactorySessionMessageDto     |             |
| StopFactorySessionDto            |             |
| UploadImageForMessageRequest     |             |
| SessionAttachment                |             |
| BeginFactorySessionAttachmentDto |             |
| SessionAttachmentUpload          |             |
| Rule                             |             |
| CreateFactoryRuleDto             |             |
| UpdateFactoryRuleDto             |             |
| DeletedRule                      |             |
| Skill                            |             |
| FactorySkillContentDto           |             |
| FactorySkillOrganizationDto      |             |
| FactorySkillInstallationDto      |             |
| FactorySkillImportDto            |             |
| WikiEntryList                    |             |
| ListWikiEntriesRequestSort       |             |
| ListWikiEntriesRequestDirection  |             |
| ListWikiEntriesRequestScope      |             |
| ListWikiEntriesRequestKind       |             |
| ListWikiEntriesRequestSource     |             |
| ListWikiEntriesRequestStatus     |             |
| WikiEntryDetail                  |             |
| DeleteFactoryWikiDto             |             |
| WikiEntryDeleted                 |             |
| CorrectFactoryWikiDto            |             |
| DeactivateFactoryWikiDto         |             |
| PromoteFactoryWikiDto            |             |
| RepositoryWikiList               |             |
| RepositoryWiki                   |             |
| GenerateFactoryDeepWikiDto       |             |
| RepositoryWikiGeneration         |             |
| Organization                     |             |
| RepositoryAccess                 |             |
| Health                           |             |
| RunPullRequest                   |             |
| StartRunTaskDto                  |             |
| RunTrigger                       |             |
| RunRemedy                        |             |
| RunPushedBranch                  |             |
| WorkAccessGrant                  |             |
| FactoryWorkGrantDto              |             |
| RunDiffHunk                      |             |
| RunQaScenario                    |             |
| RunQaEvidence                    |             |
| RunRecording                     |             |
| SessionEvent                     |             |
| SessionRun                       |             |
| SessionPullRequest               |             |
| SessionMachineStatus             |             |
| SessionUploadGrant               |             |
| RuleConditions                   |             |
| FactoryRuleConditionsDto         |             |
| SkillMetadata                    |             |
| SkillVersion                     |             |
| SkillInstallation                |             |
| SkillSource                      |             |
| WikiEntry                        |             |
| WikiEntryVersion                 |             |
| WikiEntryReceipt                 |             |
| WikiEntryApplication             |             |
| WikiPagination                   |             |
| WikiActor                        |             |
| WikiReceiptEvidence              |             |
| RepositoryWikiListItem           |             |
| RepositoryProfile                |             |
| RepositoryWikiJob                |             |
| RepositoryWikiVersion            |             |
| RepositoryWikiPage               |             |
| RepositoryWikiCitation           |             |
| RepositoryWikiState              |             |
| GithubAccount                    |             |
| GithubInstallation               |             |
| Error                            |             |

</details>
