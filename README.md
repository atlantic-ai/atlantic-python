# Atlantic Python Library

[![fern shield](https://img.shields.io/badge/%F0%9F%8C%BF-Built%20with%20Fern-brightgreen)](https://buildwithfern.com?utm_source=github&utm_medium=github&utm_campaign=readme&utm_source=Atlantic%2FPython)

The Atlantic Python library provides convenient access to the API from Python.

## Table of Contents

- [Reference](#reference)
- [Installation](#installation)
- [Usage](#usage)
- [Errors](#errors)
- [Advanced](#advanced)
  - [Retries](#retries)
  - [Timeouts](#timeouts)
  - [Redirects and Logging](#redirects-and-logging)
  - [Per-request Options](#per-request-options)
- [Contributing](#contributing)

## Reference

A full reference for this library is available [here](./reference.md).

## Installation

```sh
pip install getatlantic
```

## Usage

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

## Errors

When the API returns a non-success status code (4xx or 5xx), the SDK raises a subclass of
`ApiError` from `getatlantic.errors`. The HTTP status code is
available via `status_code` and the (typed, when the endpoint declares one) error body via `body`.

```python
from getatlantic.errors import ApiError

try:
    client.runs.start_run(
        organization_id="f0172d76-9293-450c-83a3-679ffc6bae6d",
        stream_id="f643fb0f-8df0-4115-b53d-90ab77ef1ace",
    )
except ApiError as e:
    print(e.status_code)
    print(e.body)
```

## Advanced

### Retries

Requests that fail with a retryable status code (408, 429, and 5xx) are automatically retried with
exponential backoff, up to a configured number of attempts. Configure the limit on the client, or
per call:

```python
client = Atlantic(retry={"attempts": 3})
client.runs.start_run(
    organization_id="f0172d76-9293-450c-83a3-679ffc6bae6d",
    stream_id="f643fb0f-8df0-4115-b53d-90ab77ef1ace",
    request_options={"max_retries": 1},
)
```

### Timeouts

```py
from getatlantic import Atlantic

sdk = Atlantic(timeout=10)
```

### Redirects and Logging

By default, the SDK follows HTTP redirects (3xx responses) automatically. Pass
`follow_redirects=False` to get the redirect response back as-is instead, and pass a standard
library `logging.Logger` as `logger` to log every outgoing request and its response:

```python
import logging

logger = logging.getLogger("Atlantic")
logger.setLevel(logging.INFO)
logger.addHandler(logging.StreamHandler())

client = Atlantic(follow_redirects=False, logger=logger)
```

Both can also be changed later, with `client.set_follow_redirects(False)` and
`client.set_logging(logger)`. `Authorization` and `Cookie` header values are always redacted in
logged output.

### Per-request Options

Every method accepts a `request_options` dict to override behavior for a single call — a
timeout, a retry limit, or additional headers. To send requests to a different base URL, pass
`base_url` when constructing the client.

```python
client.runs.start_run(
    organization_id="f0172d76-9293-450c-83a3-679ffc6bae6d",
    stream_id="f643fb0f-8df0-4115-b53d-90ab77ef1ace",
    request_options={
        "timeout_in_seconds": 5,
        "max_retries": 1,
        "additional_headers": {"X-Custom-Header": "value"},
    },
)
```

`additional_body_parameters` sends keys the SDK does not model — a beta field, say — without
waiting for a new release. They are merged into the request's JSON object body under the wire
names given, and override a field the SDK already serialized under the same name:

```python
client.runs.start_run(
    organization_id="f0172d76-9293-450c-83a3-679ffc6bae6d",
    stream_id="f643fb0f-8df0-4115-b53d-90ab77ef1ace",
    request_options={"additional_body_parameters": {"secret_feature_enabled": True}},
)
```

`additional_query_parameters` does the same for the query string. A list value is sent as a
repeated key, and an entry overrides a parameter the SDK already declares under that name:

```python
client.runs.start_run(
    organization_id="f0172d76-9293-450c-83a3-679ffc6bae6d",
    stream_id="f643fb0f-8df0-4115-b53d-90ab77ef1ace",
    request_options={"additional_query_parameters": {"include": ["usage", "limits"]}},
)
```

## Contributing

While we value open-source contributions to this SDK, this library is generated programmatically.
Additions made directly to this library would have to be moved over to our generation code,
otherwise they would be overwritten upon the next generated release. Feel free to open a PR as
a proof of concept, but know that we will not be able to merge it as-is. We suggest opening
an issue first to discuss with us!

On the other hand, contributions to the README are always very welcome!
