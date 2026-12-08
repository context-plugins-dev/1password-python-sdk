# Raw Reference

**Raw** endpoints, reached through `with_raw_response`, return `ApiResult[T, E]` and never raise for an API error. For the parsed endpoints, see [API Reference](api-reference.md).

> Source: [Password1Client](password1/client.py)

## Accounts

> Source: [Accounts](password1/apis/accounts.py)

<details>
<summary><code>def create_partner_account(body: CreateAccountRequest | CreateAccountRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[Account, CreatePartnerAccountErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a new third-party partner billing account for a customer through the partner billing service. Returns the activation token used to create a partner billing link for the customer to complete provisioning. Append the activation token to a 1Password partnership redemption link to create the customer's partner billing link.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.accounts.with_raw_response.create_partner_account(
    CreateAccountRequest(
        account_uid="some example string", account_type=AccountTypeCreateAccountRequest.I_, domain="some example string"
    ),
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type Account
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreatePartnerAccountErrorBody
```

**Async**

```python
result = await async_client.accounts.with_raw_response.create_partner_account(
    CreateAccountRequest(
        account_uid="some example string", account_type=AccountTypeCreateAccountRequest.I_, domain="some example string"
    ),
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type Account
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreatePartnerAccountErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[CreateAccountRequest](password1/models/create_account_request.py) \| [CreateAccountRequestDict](password1/models/create_account_request.py)</code> | The request body. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](password1/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](password1/core/results.py)&#91;[Account](password1/models/account.py), [CreatePartnerAccountErrorBody](password1/errors/create_partner_account_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[Account](password1/models/account.py)</code> -- Successfully created partner billing account

**On `Failure`**: `error` is <code>[CreatePartnerAccountErrorBody](password1/errors/create_partner_account_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 409 | <code>[Error](password1/models/error.py)</code> |
| anything unmapped | <code>[RawError](password1/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_partner_account(account_uid: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DeletePartnerAccountErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deactivates and removes a customer's third-party billing account from the partner billing service. After deletion, GET requests will no longer return account information for the customer account UID.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.accounts.with_raw_response.delete_partner_account("some example string")
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeletePartnerAccountErrorBody
```

**Async**

```python
result = await async_client.accounts.with_raw_response.delete_partner_account("some example string")
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeletePartnerAccountErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>account_uid</code> | <code>str</code> | The unique identifier for the customer's billing account, supplied by the partner. Can be up to 200 characters long with alphanumeric characters (A-Z, a-z, 0-9), hyphens, and periods. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](password1/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](password1/core/results.py)&#91;None, [DeletePartnerAccountErrorBody](password1/errors/delete_partner_account_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DeletePartnerAccountErrorBody](password1/errors/delete_partner_account_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 401, 404 | <code>[Error](password1/models/error.py)</code> |
| anything unmapped | <code>[RawError](password1/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_partner_account(account_uid: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[Account, GetPartnerAccountErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns details about a customer's partner billing account, including the account type, domain, status, activation token, and scheduled end date if applicable.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.accounts.with_raw_response.get_partner_account("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type Account
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetPartnerAccountErrorBody
```

**Async**

```python
result = await async_client.accounts.with_raw_response.get_partner_account("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type Account
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetPartnerAccountErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>account_uid</code> | <code>str</code> | The unique identifier for the customer's billing account, supplied by the partner. Can be up to 200 characters long with alphanumeric characters (A-Z, a-z, 0-9), hyphens, and periods. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](password1/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](password1/core/results.py)&#91;[Account](password1/models/account.py), [GetPartnerAccountErrorBody](password1/errors/get_partner_account_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[Account](password1/models/account.py)</code> -- Successfully retrieved account details

**On `Failure`**: `error` is <code>[GetPartnerAccountErrorBody](password1/errors/get_partner_account_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 401, 404 | <code>[Error](password1/models/error.py)</code> |
| anything unmapped | <code>[RawError](password1/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_partner_account(account_uid: str, body: UpdateAccountRequest | UpdateAccountRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[Account, UpdatePartnerAccountErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates the date and time a customer's billing account is scheduled to be removed from the partner billing service. Use this endpoint to extend or shorten the billing period for a customer.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.accounts.with_raw_response.update_partner_account("some example string", UpdateAccountRequest())
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type Account
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdatePartnerAccountErrorBody
```

**Async**

```python
result = await async_client.accounts.with_raw_response.update_partner_account(
    "some example string", UpdateAccountRequest()
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type Account
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdatePartnerAccountErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>account_uid</code> | <code>str</code> | The unique identifier for the customer's billing account, supplied by the partner. Can be up to 200 characters long with alphanumeric characters (A-Z, a-z, 0-9), hyphens, and periods. |
| <code>body</code> | <code>[UpdateAccountRequest](password1/models/update_account_request.py) \| [UpdateAccountRequestDict](password1/models/update_account_request.py)</code> | The request body. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](password1/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](password1/core/results.py)&#91;[Account](password1/models/account.py), [UpdatePartnerAccountErrorBody](password1/errors/update_partner_account_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[Account](password1/models/account.py)</code> -- Successfully updated account

**On `Failure`**: `error` is <code>[UpdatePartnerAccountErrorBody](password1/errors/update_partner_account_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 404 | <code>[Error](password1/models/error.py)</code> |
| anything unmapped | <code>[RawError](password1/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Activity

> Source: [Activity](password1/apis/activity.py)

<details>
<summary><code>def get_api_activity(*, limit: int | None = 50, offset: int | None = 0, request_options: RequestOptionsOrDict | None = None) -> ApiResult[list[ApiRequest], GetApiActivityErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Send a `GET` request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.activity.with_raw_response.get_api_activity(limit=10, offset=50)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type list[ApiRequest]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetApiActivityErrorBody
```

**Async**

```python
result = await async_client.activity.with_raw_response.get_api_activity(limit=10, offset=50)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type list[ApiRequest]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetApiActivityErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>limit</code> | <code>int \| None</code> | How many API Events should be retrieved in a single request.<br>**Default**: <code>50</code> |
| <code>offset</code> | <code>int \| None</code> | How far into the collection of API Events should the response start<br>**Default**: <code>0</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](password1/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](password1/core/results.py)&#91;list&#91;[ApiRequest](password1/models/api_request.py)&#93;, [GetApiActivityErrorBody](password1/errors/get_api_activity_error.py)&#93;</code>

**On `Success`**: `payload` is <code>list&#91;[ApiRequest](password1/models/api_request.py)&#93;</code> -- OK

**On `Failure`**: `error` is <code>[GetApiActivityErrorBody](password1/errors/get_api_activity_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 401 | <code>[ErrorResponse](password1/models/error_response.py)</code> |
| anything unmapped | <code>[RawError](password1/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_activity(*, limit: int | None = 50, offset: int | None = 0, request_options: RequestOptionsOrDict | None = None) -> ApiResult[list[ApiRequest], ListActivityErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns a list of API requests that have been made to the Connect server. Each activity entry includes the request method, path, timestamp, and result status.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.activity.with_raw_response.list_activity()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type list[ApiRequest]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListActivityErrorBody
```

**Async**

```python
result = await async_client.activity.with_raw_response.list_activity()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type list[ApiRequest]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListActivityErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>limit</code> | <code>int \| None</code> | Maximum number of activity records to return.<br>**Default**: <code>50</code> |
| <code>offset</code> | <code>int \| None</code> | Number of activity records to skip before returning results.<br>**Default**: <code>0</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](password1/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](password1/core/results.py)&#91;list&#91;[ApiRequest](password1/models/api_request.py)&#93;, [ListActivityErrorBody](password1/errors/list_activity_error.py)&#93;</code>

**On `Success`**: `payload` is <code>list&#91;[ApiRequest](password1/models/api_request.py)&#93;</code> -- Successfully retrieved activity log

**On `Failure`**: `error` is <code>[ListActivityErrorBody](password1/errors/list_activity_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 401 | <code>[Error1PasswordConnectActivityApi](password1/models/error1_password_connect_activity_api.py)</code> |
| anything unmapped | <code>[RawError](password1/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Applications

> Source: [Applications](password1/apis/applications.py)

<details>
<summary><code>def get_api_apps_v1(*, filter_: str | None = None, q: str | None = None, since: RFC3339DateTime | None = None, until: RFC3339DateTime | None = None, after: str | None = None, limit: int | None = 100, request_options: RequestOptionsOrDict | None = None) -> ApiResult[CustomerAppPage, GetApiAppsV1ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns a paginated list of the applications in your organization. Use `filter` and
`q` to narrow the results, and follow the `next` link (also provided in the
`link` response header) to page through large result sets.

**Required scope:** `Apps.Read` (Read-only access to applications)

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.applications.with_raw_response.get_api_apps_v1()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CustomerAppPage
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetApiAppsV1ErrorBody
```

**Async**

```python
result = await async_client.applications.with_raw_response.get_api_apps_v1()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CustomerAppPage
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetApiAppsV1ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>filter_</code> | <code>str \| None</code> | A SCIM-style filter expression restricting the items returned. See the Filtering section of the introduction for the operators and syntax; the filterable fields are listed per resource.<br><br>**Filterable fields**<br><br>- **string:** `createdBy.email`, `createdBy.name`, `createdBy.userId`, `description`, `id`, `instanceName`, `licenses[name]`, `logoUrl`, `mainCategory.id`, `mainCategory.name`, `name`, `otherCategories[id]`, `otherCategories[name]`, `riskLevel`, `signOnUrl`, `status`, `vendor.id`, `vendor.name`<br>- **date:** `createdDtm`, `lastModifiedDtm`, `licenses[lastModifiedDtm]`, `licenses[renewalDate]`, `licenses[startDate]`, `licenses[terminatedDate]`<br>- **boolean:** `deleted`<br>- **custom fields:** `customFields.<name>`<br><br>**Filter examples**<br><br>- `name eq "Zoom"` — The application named Zoom<br>- `name sw "Bam"` — Applications whose name starts with "Bam", e.g. BambooHR<br>- `vendor.name eq "Microsoft"` — Applications whose vendor is Microsoft<br>- `licenses[renewalDate ge "2022-01-01"]` — Applications with a license that renews on or after 1 Jan 2022<br>- `not (licenses[name] pr)` — Applications with no license plans<br>- `lastModifiedDtm ge "2021-06-01"` — Applications modified on or after 1 Jun 2021<br>- `deleted eq true` — Show deleted applications (excluded by default)<br>**Default**: <code>None</code> |
| <code>q</code> | <code>str \| None</code> | Free-text search across the resource's displayable fields.<br>**Default**: <code>None</code> |
| <code>since</code> | <code>RFC3339DateTime \| None</code> | Only return items modified at or after this ISO-8601 timestamp.<br>**Default**: <code>None</code> |
| <code>until</code> | <code>RFC3339DateTime \| None</code> | Only return items modified at or before this ISO-8601 timestamp.<br>**Default**: <code>None</code> |
| <code>after</code> | <code>str \| None</code> | Opaque pagination cursor supplied by SaaS Manager via the `link` response header and the `next` field.<br>**Default**: <code>None</code> |
| <code>limit</code> | <code>int \| None</code> | Maximum number of items to return per page (default 100, maximum 1000).<br>**Default**: <code>100</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](password1/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](password1/core/results.py)&#91;[CustomerAppPage](password1/models/customer_app_page.py), [GetApiAppsV1ErrorBody](password1/errors/get_api_apps_v1_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[CustomerAppPage](password1/models/customer_app_page.py)</code> -- OK

**On `Failure`**: `error` is <code>[GetApiAppsV1ErrorBody](password1/errors/get_api_apps_v1_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ErrorSaaSManagerApplicationsApi](password1/models/error_saa_s_manager_applications_api.py)</code> |
| 401, 403 | <code>[RawError](password1/core/results.py)</code> |
| anything unmapped | <code>[RawError](password1/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_api_apps_v1_by_app_id(app_id: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[App, GetApiAppsV1ByAppIdErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Fetches a single application (a managed SaaS app in your organization) by its ID.

**Required scope:** `Apps.Read` (Read-only access to applications)

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.applications.with_raw_response.get_api_apps_v1_by_app_id("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type App
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetApiAppsV1ByAppIdErrorBody
```

**Async**

```python
result = await async_client.applications.with_raw_response.get_api_apps_v1_by_app_id("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type App
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetApiAppsV1ByAppIdErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>app_id</code> | <code>str</code> | The application's SaaS Manager ID. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](password1/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](password1/core/results.py)&#91;[App](password1/models/app.py), [GetApiAppsV1ByAppIdErrorBody](password1/errors/get_api_apps_v1_by_app_id_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[App](password1/models/app.py)</code> -- OK

**On `Failure`**: `error` is <code>[GetApiAppsV1ByAppIdErrorBody](password1/errors/get_api_apps_v1_by_app_id_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404 | <code>[ErrorSaaSManagerApplicationsApi](password1/models/error_saa_s_manager_applications_api.py)</code> |
| 401, 403 | <code>[RawError](password1/core/results.py)</code> |
| anything unmapped | <code>[RawError](password1/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_api_apps_v1_by_app_id_users(app_id: str, *, filter_: str | None = None, q: str | None = None, since: RFC3339DateTime | None = None, until: RFC3339DateTime | None = None, after: str | None = None, limit: int | None = 100, request_options: RequestOptionsOrDict | None = None) -> ApiResult[CustomerAppUserPage, GetApiAppsV1ByAppIdUsersErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns a paginated list of the accounts (users) on a given application. Follow the
`next` link to page through large result sets.

**Required scope:** `Apps.Users.Read` (Read-only access to application accounts)

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.applications.with_raw_response.get_api_apps_v1_by_app_id_users("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CustomerAppUserPage
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetApiAppsV1ByAppIdUsersErrorBody
```

**Async**

```python
result = await async_client.applications.with_raw_response.get_api_apps_v1_by_app_id_users("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CustomerAppUserPage
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetApiAppsV1ByAppIdUsersErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>app_id</code> | <code>str</code> | Value sent with the request. |
| <code>filter_</code> | <code>str \| None</code> | A SCIM-style filter expression restricting the items returned. See the Filtering section of the introduction for the operators and syntax; the filterable fields are listed per resource.<br><br>**Filterable fields**<br><br>- **string:** `email`, `id`, `name`, `status`<br>- **date:** `lastLoginDtm`, `lastModifiedDtm`<br>- **boolean:** `deleted`<br><br><br>**Filter examples**<br><br>- `status eq "Active"` — Accounts that are currently active<br>- `email co "@example.com"` — Accounts with an example.com email address<br>- `lastLoginDtm ge "2024-01-01"` — Accounts that logged in on or after 1 Jan 2024<br>- `not (lastLoginDtm pr)` — Accounts that have never logged in<br>- `deleted eq true` — Show deleted accounts (excluded by default)<br>**Default**: <code>None</code> |
| <code>q</code> | <code>str \| None</code> | Free-text search across the resource's displayable fields.<br>**Default**: <code>None</code> |
| <code>since</code> | <code>RFC3339DateTime \| None</code> | Only return items modified at or after this ISO-8601 timestamp.<br>**Default**: <code>None</code> |
| <code>until</code> | <code>RFC3339DateTime \| None</code> | Only return items modified at or before this ISO-8601 timestamp.<br>**Default**: <code>None</code> |
| <code>after</code> | <code>str \| None</code> | Opaque pagination cursor supplied by SaaS Manager via the `link` response header and the `next` field.<br>**Default**: <code>None</code> |
| <code>limit</code> | <code>int \| None</code> | Maximum number of items to return per page (default 100, maximum 1000).<br>**Default**: <code>100</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](password1/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](password1/core/results.py)&#91;[CustomerAppUserPage](password1/models/customer_app_user_page.py), [GetApiAppsV1ByAppIdUsersErrorBody](password1/errors/get_api_apps_v1_by_app_id_users_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[CustomerAppUserPage](password1/models/customer_app_user_page.py)</code> -- OK

**On `Failure`**: `error` is <code>[GetApiAppsV1ByAppIdUsersErrorBody](password1/errors/get_api_apps_v1_by_app_id_users_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ErrorSaaSManagerApplicationsApi](password1/models/error_saa_s_manager_applications_api.py)</code> |
| 401, 403 | <code>[RawError](password1/core/results.py)</code> |
| anything unmapped | <code>[RawError](password1/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_api_apps_v1_categories(*, request_options: RequestOptionsOrDict | None = None) -> ApiResult[HierarchicalTag, GetApiAppsV1CategoriesErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns the application category tags as a nested hierarchy.

**Required scope:** `Apps.Read` (Read-only access to applications)

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.applications.with_raw_response.get_api_apps_v1_categories()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type HierarchicalTag
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetApiAppsV1CategoriesErrorBody
```

**Async**

```python
result = await async_client.applications.with_raw_response.get_api_apps_v1_categories()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type HierarchicalTag
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetApiAppsV1CategoriesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>request_options</code> | <code>[RequestOptionsOrDict](password1/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](password1/core/results.py)&#91;[HierarchicalTag](password1/models/hierarchical_tag.py), [GetApiAppsV1CategoriesErrorBody](password1/errors/get_api_apps_v1_categories_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[HierarchicalTag](password1/models/hierarchical_tag.py)</code> -- OK

**On `Failure`**: `error` is <code>[GetApiAppsV1CategoriesErrorBody](password1/errors/get_api_apps_v1_categories_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 401, 403 | <code>[RawError](password1/core/results.py)</code> |
| anything unmapped | <code>[RawError](password1/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_api_apps_v1_customfields(*, filter_: str | None = None, q: str | None = None, since: RFC3339DateTime | None = None, until: RFC3339DateTime | None = None, after: str | None = None, limit: int | None = 100, request_options: RequestOptionsOrDict | None = None) -> ApiResult[CustomerAppFieldPage, GetApiAppsV1CustomfieldsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns the application custom fields defined for your organization. Use the field
`lookupKey` values as the keys of the `customFields` object when creating or
updating an application.

**Required scope:** `Apps.Read` (Read-only access to applications)

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.applications.with_raw_response.get_api_apps_v1_customfields()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CustomerAppFieldPage
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetApiAppsV1CustomfieldsErrorBody
```

**Async**

```python
result = await async_client.applications.with_raw_response.get_api_apps_v1_customfields()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CustomerAppFieldPage
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetApiAppsV1CustomfieldsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>filter_</code> | <code>str \| None</code> | A SCIM-style filter expression restricting the items returned. See the Filtering section of the introduction for the operators and syntax; the filterable fields are listed per resource.<br>**Default**: <code>None</code> |
| <code>q</code> | <code>str \| None</code> | Free-text search across the resource's displayable fields.<br>**Default**: <code>None</code> |
| <code>since</code> | <code>RFC3339DateTime \| None</code> | Only return items modified at or after this ISO-8601 timestamp.<br>**Default**: <code>None</code> |
| <code>until</code> | <code>RFC3339DateTime \| None</code> | Only return items modified at or before this ISO-8601 timestamp.<br>**Default**: <code>None</code> |
| <code>after</code> | <code>str \| None</code> | Opaque pagination cursor supplied by SaaS Manager via the `link` response header and the `next` field.<br>**Default**: <code>None</code> |
| <code>limit</code> | <code>int \| None</code> | Maximum number of items to return per page (default 100, maximum 1000).<br>**Default**: <code>100</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](password1/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](password1/core/results.py)&#91;[CustomerAppFieldPage](password1/models/customer_app_field_page.py), [GetApiAppsV1CustomfieldsErrorBody](password1/errors/get_api_apps_v1_customfields_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[CustomerAppFieldPage](password1/models/customer_app_field_page.py)</code> -- OK

**On `Failure`**: `error` is <code>[GetApiAppsV1CustomfieldsErrorBody](password1/errors/get_api_apps_v1_customfields_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 401, 403 | <code>[RawError](password1/core/results.py)</code> |
| anything unmapped | <code>[RawError](password1/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def patch_api_apps_v1_by_id(id_: str, body: AppPatch | AppPatchDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[App, PatchApiAppsV1ByIdErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Partially updates an application: only the fields present in the request body are changed.
Omitting a field leaves it untouched, whereas sending an explicit `null` clears it. At
least one field must be supplied.

**Required scope:** `Apps.Write` (Write access to applications)

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.applications.with_raw_response.patch_api_apps_v1_by_id(
    "some example string", AppPatch(instance_name="EMEA Sales", status=StatusAppPatch.ACCEPTED)
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type App
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PatchApiAppsV1ByIdErrorBody
```

**Async**

```python
result = await async_client.applications.with_raw_response.patch_api_apps_v1_by_id(
    "some example string", AppPatch(instance_name="EMEA Sales", status=StatusAppPatch.ACCEPTED)
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type App
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PatchApiAppsV1ByIdErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>str</code> | The application's SaaS Manager ID. |
| <code>body</code> | <code>[AppPatch](password1/models/app_patch.py) \| [AppPatchDict](password1/models/app_patch.py)</code> | The request body. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](password1/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](password1/core/results.py)&#91;[App](password1/models/app.py), [PatchApiAppsV1ByIdErrorBody](password1/errors/patch_api_apps_v1_by_id_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[App](password1/models/app.py)</code> -- OK

**On `Failure`**: `error` is <code>[PatchApiAppsV1ByIdErrorBody](password1/errors/patch_api_apps_v1_by_id_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404 | <code>[ErrorSaaSManagerApplicationsApi](password1/models/error_saa_s_manager_applications_api.py)</code> |
| 401, 403 | <code>[RawError](password1/core/results.py)</code> |
| anything unmapped | <code>[RawError](password1/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def post_api_apps_v1(body: AppPost | AppPostDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[App, PostApiAppsV1ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Adds a managed application to your organization. Identify the underlying app with either
`globalAppId` or `globalAppName` (exactly one is required). When supplying a name
that does not match an app in the global catalog, supply `vendorName` and a new local
vendor is created. Returns 409 if the application already exists.

**Required scope:** `Apps.Write` (Write access to applications)

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.applications.with_raw_response.post_api_apps_v1(
    AppPost(global_app_name="Zoom", instance_name="Sales", status=StatusAppPost.MANAGED)
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type App
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PostApiAppsV1ErrorBody
```

**Async**

```python
result = await async_client.applications.with_raw_response.post_api_apps_v1(
    AppPost(global_app_name="Zoom", instance_name="Sales", status=StatusAppPost.MANAGED)
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type App
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PostApiAppsV1ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[AppPost](password1/models/app_post.py) \| [AppPostDict](password1/models/app_post.py)</code> | The request body. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](password1/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](password1/core/results.py)&#91;[App](password1/models/app.py), [PostApiAppsV1ErrorBody](password1/errors/post_api_apps_v1_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[App](password1/models/app.py)</code> -- Created

**On `Failure`**: `error` is <code>[PostApiAppsV1ErrorBody](password1/errors/post_api_apps_v1_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 409 | <code>[ErrorSaaSManagerApplicationsApi](password1/models/error_saa_s_manager_applications_api.py)</code> |
| 401, 403 | <code>[RawError](password1/core/results.py)</code> |
| anything unmapped | <code>[RawError](password1/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## AuditEvents

> Source: [AuditEvents](password1/apis/audit_events.py)

<details>
<summary><code>def list_audit_events_v2(body: EventRequest | EventRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[AuditEventResponse, ListAuditEventsV2ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns information about actions performed by team members within a 1Password account. Each record includes when an action was performed and by whom, along with details about the type and object of the action. The request must include either a cursor from a previous response or a ResetCursor object with a start time.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.audit_events.with_raw_response.list_audit_events_v2(EventRequest())
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type AuditEventResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListAuditEventsV2ErrorBody
```

**Async**

```python
result = await async_client.audit_events.with_raw_response.list_audit_events_v2(EventRequest())
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type AuditEventResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListAuditEventsV2ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[EventRequest](password1/models/event_request.py) \| [EventRequestDict](password1/models/event_request.py)</code> | The request body. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](password1/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](password1/core/results.py)&#91;[AuditEventResponse](password1/models/audit_event_response.py), [ListAuditEventsV2ErrorBody](password1/errors/list_audit_events_v2_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[AuditEventResponse](password1/models/audit_event_response.py)</code> -- Successfully retrieved audit events

**On `Failure`**: `error` is <code>[ListAuditEventsV2ErrorBody](password1/errors/list_audit_events_v2_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 401, 429 | <code>[Error1PasswordEventsAuditEventsApi](password1/models/error1_password_events_audit_events_api.py)</code> |
| anything unmapped | <code>[RawError](password1/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## AuditLog

> Source: [AuditLog](password1/apis/audit_log.py)

<details>
<summary><code>def get_api_audit_v1_logs(*, filter_: str | None = None, q: str | None = None, since: RFC3339DateTime | None = None, until: RFC3339DateTime | None = None, after: str | None = None, limit: int | None = 100, request_options: RequestOptionsOrDict | None = None) -> ApiResult[LogEvents, GetApiAuditV1LogsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns audit log events for your organization, oldest first.

The audit log is a continuous, append-only stream. Pagination is cursor-based but differs
from the rest of the SaaS Manager API: the response's `next` field (and the `link` response
header, `rel="next"`) always returns a cursor URL — even on the last page — so you can keep
following it to receive new events as they are written. Page until no further `results` are
returned, then poll the same `next` URL periodically to pick up new events.

Narrow results with `since`/`until` (a time window — by default the last 7 days),
a SCIM-style `filter` (all operators except `[ ]`), or a free-text `q` query (matches the
actor/target name, target email, and exactly matches event ID, event type, target ID and
target type). Use `sortOrder=DESCENDING` to return newest events first. `limit` defaults to
100 (maximum 1000).

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.audit_log.with_raw_response.get_api_audit_v1_logs()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type LogEvents
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetApiAuditV1LogsErrorBody
```

**Async**

```python
result = await async_client.audit_log.with_raw_response.get_api_audit_v1_logs()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type LogEvents
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetApiAuditV1LogsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>filter_</code> | <code>str \| None</code> | A SCIM-style filter expression restricting the items returned. See the Filtering section of the introduction for the operators and syntax; the filterable fields are listed per resource.<br><br>**Filterable fields**<br><br>- **string:** `actor.alternateId`, `actor.detail`, `actor.displayName`, `actor.id`, `actor.type`, `client.ipAddress`, `details`, `eventType`, `target.alternateId`, `target.displayName`, `target.id`, `target.type`<br>- **number:** `id`, `uuid`<br>- **date:** `published`<br><br><br>**Filter examples**<br><br>- `eventType eq "employee_login_success"` — Successful login events<br>- `eventType sw "integration_"` — All integration-related events<br>- `actor.alternateId eq "john.doe@example.com"` — Events performed by this user<br>- `target.type eq "CustomerApp"` — Events whose target is an application<br>- `client.ipAddress eq "142.214.38.15"` — Events originating from this IP address<br>- `published ge "2024-01-01"` — Events published on or after 1 Jan 2024<br>**Default**: <code>None</code> |
| <code>q</code> | <code>str \| None</code> | Free-text search across the resource's displayable fields.<br>**Default**: <code>None</code> |
| <code>since</code> | <code>RFC3339DateTime \| None</code> | Only return items modified at or after this ISO-8601 timestamp.<br>**Default**: <code>None</code> |
| <code>until</code> | <code>RFC3339DateTime \| None</code> | Only return items modified at or before this ISO-8601 timestamp.<br>**Default**: <code>None</code> |
| <code>after</code> | <code>str \| None</code> | Opaque pagination cursor supplied by SaaS Manager via the `link` response header and the `next` field.<br>**Default**: <code>None</code> |
| <code>limit</code> | <code>int \| None</code> | Maximum number of items to return per page (default 100, maximum 1000).<br>**Default**: <code>100</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](password1/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](password1/core/results.py)&#91;[LogEvents](password1/models/log_events.py), [GetApiAuditV1LogsErrorBody](password1/errors/get_api_audit_v1_logs_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[LogEvents](password1/models/log_events.py)</code> -- OK

**On `Failure`**: `error` is <code>[GetApiAuditV1LogsErrorBody](password1/errors/get_api_audit_v1_logs_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ErrorSaaSManagerApplicationsApi](password1/models/error_saa_s_manager_applications_api.py)</code> |
| anything unmapped | <code>[RawError](password1/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Authentication

> Source: [Authentication](password1/apis/authentication.py)

<details>
<summary><code>def get_connect_authorize(response_type: str, client_id: str, redirect_uri: str, scope: str, *, state: str | None = None, prompt: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, RawError]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Redirects the user to the SaaS Manager consent screen. After the user consents, the browser is redirected back to `redirect_uri` with a `code` (and `state`) query parameter, which you then exchange for a token at `/connect/token`. This is a browser-redirect endpoint, not a JSON API call.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.authentication.with_raw_response.get_connect_authorize(
    "some example string", "some example string", "some example string", "some example string"
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

**Async**

```python
result = await async_client.authentication.with_raw_response.get_connect_authorize(
    "some example string", "some example string", "some example string", "some example string"
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>response_type</code> | <code>str</code> | Must be `code`. |
| <code>client_id</code> | <code>str</code> | The app's client ID. |
| <code>redirect_uri</code> | <code>str</code> | The URL to redirect back to; must match a redirect URI configured on the app. |
| <code>scope</code> | <code>str</code> | Space-separated scopes to request. |
| <code>state</code> | <code>str \| None</code> | An opaque value echoed back on the redirect; use it to maintain state and prevent CSRF.<br>**Default**: <code>None</code> |
| <code>prompt</code> | <code>str \| None</code> | Force `login` (re-authenticate) or `consent` (re-consent).<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](password1/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](password1/core/results.py)&#91;None, [RawError](password1/core/results.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[RawError](password1/core/results.py)</code>

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def post_connect_token(grant_type: GrantTypeOrStr, *, scope: str | None = None, code: str | None = None, redirect_uri: str | None = None, refresh_token: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[TokenResponse, PostConnectTokenErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Exchanges client credentials (or an authorization code / refresh token) for an access token. The client ID and secret are sent via HTTP Basic authentication. The body is `application/x-www-form-urlencoded`.

- **Client Credentials:** `grant_type=client_credentials` (optional `scope`).
- **Authorization Code:** `grant_type=authorization_code` with `code` and `redirect_uri`.
- **Refresh:** `grant_type=refresh_token` with `refresh_token` (requires the `offline_access` scope).

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.authentication.with_raw_response.post_connect_token(GrantType.CLIENT_CREDENTIALS)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type TokenResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PostConnectTokenErrorBody
```

**Async**

```python
result = await async_client.authentication.with_raw_response.post_connect_token(GrantType.CLIENT_CREDENTIALS)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type TokenResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PostConnectTokenErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>grant_type</code> | <code>[GrantTypeOrStr](password1/models/enums/grant_type.py)</code> | The OAuth 2.0 grant type. |
| <code>scope</code> | <code>str \| None</code> | Space-separated scopes to request. Defaults to all scopes configured for the app.<br>**Default**: <code>None</code> |
| <code>code</code> | <code>str \| None</code> | The authorization code (Authorization Code flow).<br>**Default**: <code>None</code> |
| <code>redirect_uri</code> | <code>str \| None</code> | Must match the redirect URI from the authorization request (Authorization Code flow).<br>**Default**: <code>None</code> |
| <code>refresh_token</code> | <code>str \| None</code> | The refresh token (Refresh flow).<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](password1/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](password1/core/results.py)&#91;[TokenResponse](password1/models/token_response.py), [PostConnectTokenErrorBody](password1/errors/post_connect_token_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[TokenResponse](password1/models/token_response.py)</code> -- The access token.

**On `Failure`**: `error` is <code>[PostConnectTokenErrorBody](password1/errors/post_connect_token_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ConnectToken400ErrorPostConnectToken](password1/models/connect_token400_error_post_connect_token.py)</code> |
| anything unmapped | <code>[RawError](password1/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Contracts

> Source: [Contracts](password1/apis/contracts.py)

<details>
<summary><code>def delete_api_contracts_v1_by_id(id_: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DeleteApiContractsV1ByIdErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes a contract by its SaaS Manager ID or by your own external ID.

**Required scope:** `Contracts.Write` (Write access to contracts)

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.contracts.with_raw_response.delete_api_contracts_v1_by_id("some example string")
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteApiContractsV1ByIdErrorBody
```

**Async**

```python
result = await async_client.contracts.with_raw_response.delete_api_contracts_v1_by_id("some example string")
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteApiContractsV1ByIdErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>str</code> | The contract's SaaS Manager ID, or the external ID you assigned when importing it. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](password1/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](password1/core/results.py)&#91;None, [DeleteApiContractsV1ByIdErrorBody](password1/errors/delete_api_contracts_v1_by_id_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DeleteApiContractsV1ByIdErrorBody](password1/errors/delete_api_contracts_v1_by_id_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 401, 403 | <code>[RawError](password1/core/results.py)</code> |
| 404 | <code>[ErrorSaaSManagerApplicationsApi](password1/models/error_saa_s_manager_applications_api.py)</code> |
| anything unmapped | <code>[RawError](password1/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_api_contracts_v1(*, filter_: str | None = None, q: str | None = None, since: RFC3339DateTime | None = None, until: RFC3339DateTime | None = None, after: str | None = None, limit: int | None = 100, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ContractPage, GetApiContractsV1ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns a paginated list of the contracts in your organization. Use `filter` and
`q` to narrow the results, and follow the `next` link (also provided in the
`link` response header) to page through large result sets.

**Required scope:** `Contracts.Read` (Read-only access to contracts)

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.contracts.with_raw_response.get_api_contracts_v1()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ContractPage
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetApiContractsV1ErrorBody
```

**Async**

```python
result = await async_client.contracts.with_raw_response.get_api_contracts_v1()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ContractPage
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetApiContractsV1ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>filter_</code> | <code>str \| None</code> | A SCIM-style filter expression restricting the items returned. See the Filtering section of the introduction for the operators and syntax; the filterable fields are listed per resource.<br><br>**Filterable fields**<br><br>- **string:** `createdBy.email`, `createdBy.name`, `createdBy.userId`, `documents[description]`, `documents[id]`, `documents[linkUrl]`, `externalId`, `id`, `lastModifiedBy.email`, `lastModifiedBy.name`, `lastModifiedBy.userId`, `lineItems[currency]`, `lineItems[description]`, `lineItems[externalId]`, `lineItems[id]`, `lineItems[notes]`, `notes`, `paymentMethod`, `type`, `vendorName`<br>- **number:** `lineItems[amount]`, `lineItems[unitCount]`, `terminationNoticeDays`<br>- **date:** `agreementDate`, `createdDtm`, `lastModifiedDtm`, `lineItems[endDate]`, `lineItems[startDate]`, `renewalDate`, `startDate`<br>- **boolean:** `deleted`, `isAutomaticRenewal`<br><br><br>**Filter examples**<br><br>- `vendorName eq "Agilebits Inc"` — Contracts whose vendor is "Agilebits Inc"<br>- `vendorName sw "Micros"` — Contracts with vendors starting with "Micros", e.g. "Microsoft"<br>- `lineItems[unitCount gt 100]` — Contracts with a line item of more than 100 units<br>- `isAutomaticRenewal eq true` — Contracts that automatically renew<br>- `agreementDate ge "2021-06-01"` — Contracts with agreement dates on or after 1 Jun 2021<br>**Default**: <code>None</code> |
| <code>q</code> | <code>str \| None</code> | Free-text search across the resource's displayable fields.<br>**Default**: <code>None</code> |
| <code>since</code> | <code>RFC3339DateTime \| None</code> | Only return items modified at or after this ISO-8601 timestamp.<br>**Default**: <code>None</code> |
| <code>until</code> | <code>RFC3339DateTime \| None</code> | Only return items modified at or before this ISO-8601 timestamp.<br>**Default**: <code>None</code> |
| <code>after</code> | <code>str \| None</code> | Opaque pagination cursor supplied by SaaS Manager via the `link` response header and the `next` field.<br>**Default**: <code>None</code> |
| <code>limit</code> | <code>int \| None</code> | Maximum number of items to return per page (default 100, maximum 1000).<br>**Default**: <code>100</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](password1/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](password1/core/results.py)&#91;[ContractPage](password1/models/contract_page.py), [GetApiContractsV1ErrorBody](password1/errors/get_api_contracts_v1_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ContractPage](password1/models/contract_page.py)</code> -- OK

**On `Failure`**: `error` is <code>[GetApiContractsV1ErrorBody](password1/errors/get_api_contracts_v1_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ErrorSaaSManagerApplicationsApi](password1/models/error_saa_s_manager_applications_api.py)</code> |
| 401, 403 | <code>[RawError](password1/core/results.py)</code> |
| anything unmapped | <code>[RawError](password1/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_api_contracts_v1_by_id(id_: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[Contract, GetApiContractsV1ByIdErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Fetches a single contract by its SaaS Manager ID or by your own external ID.

**Required scope:** `Contracts.Read` (Read-only access to contracts)

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.contracts.with_raw_response.get_api_contracts_v1_by_id("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type Contract
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetApiContractsV1ByIdErrorBody
```

**Async**

```python
result = await async_client.contracts.with_raw_response.get_api_contracts_v1_by_id("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type Contract
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetApiContractsV1ByIdErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>str</code> | The contract's SaaS Manager ID, or the external ID you assigned when importing it. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](password1/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](password1/core/results.py)&#91;[Contract](password1/models/contract.py), [GetApiContractsV1ByIdErrorBody](password1/errors/get_api_contracts_v1_by_id_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[Contract](password1/models/contract.py)</code> -- OK

**On `Failure`**: `error` is <code>[GetApiContractsV1ByIdErrorBody](password1/errors/get_api_contracts_v1_by_id_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 401, 403 | <code>[RawError](password1/core/results.py)</code> |
| 404 | <code>[ErrorSaaSManagerApplicationsApi](password1/models/error_saa_s_manager_applications_api.py)</code> |
| anything unmapped | <code>[RawError](password1/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def put_api_contracts_v1(body: Contract | ContractDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[Contract, PutApiContractsV1ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a contract, or updates an existing one matched by its `id` or your own
`externalId`. Either all line items carry an `externalId` or none do. Set the
business owner with `businessOwnerEmail`.

**Required scope:** `Contracts.Write` (Write access to contracts)

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.contracts.with_raw_response.put_api_contracts_v1(Contract())
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type Contract
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PutApiContractsV1ErrorBody
```

**Async**

```python
result = await async_client.contracts.with_raw_response.put_api_contracts_v1(Contract())
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type Contract
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PutApiContractsV1ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[Contract](password1/models/contract.py) \| [ContractDict](password1/models/contract.py)</code> | The request body. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](password1/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](password1/core/results.py)&#91;[Contract](password1/models/contract.py), [PutApiContractsV1ErrorBody](password1/errors/put_api_contracts_v1_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[Contract](password1/models/contract.py)</code> -- OK

**On `Failure`**: `error` is <code>[PutApiContractsV1ErrorBody](password1/errors/put_api_contracts_v1_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ErrorSaaSManagerApplicationsApi](password1/models/error_saa_s_manager_applications_api.py)</code> |
| 401, 403 | <code>[RawError](password1/core/results.py)</code> |
| anything unmapped | <code>[RawError](password1/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Devices

> Source: [Devices](password1/apis/devices.py)

<details>
<summary><code>def delete_api_assets_v1_by_id(id_: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DeleteApiAssetsV1ByIdErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes the device with the given SaaS Manager ID.

**Required scope:** `Assets.Write` (Write access to devices)

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.devices.with_raw_response.delete_api_assets_v1_by_id("some example string")
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteApiAssetsV1ByIdErrorBody
```

**Async**

```python
result = await async_client.devices.with_raw_response.delete_api_assets_v1_by_id("some example string")
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteApiAssetsV1ByIdErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>str</code> | The device's SaaS Manager ID. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](password1/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](password1/core/results.py)&#91;None, [DeleteApiAssetsV1ByIdErrorBody](password1/errors/delete_api_assets_v1_by_id_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DeleteApiAssetsV1ByIdErrorBody](password1/errors/delete_api_assets_v1_by_id_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 401, 403 | <code>[RawError](password1/core/results.py)</code> |
| 404 | <code>[ErrorSaaSManagerApplicationsApi](password1/models/error_saa_s_manager_applications_api.py)</code> |
| anything unmapped | <code>[RawError](password1/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_api_assets_v1(*, filter_: str | None = None, q: str | None = None, since: RFC3339DateTime | None = None, until: RFC3339DateTime | None = None, after: str | None = None, limit: int | None = 100, request_options: RequestOptionsOrDict | None = None) -> ApiResult[DevicePage, GetApiAssetsV1ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns a paginated list of the devices in your organization. Use `filter` and
`q` to narrow the results, and follow the `next` link (also provided in the
`link` response header) to page through large result sets.

**Required scope:** `Assets.Read` (Read-only access to devices)

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.devices.with_raw_response.get_api_assets_v1()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DevicePage
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetApiAssetsV1ErrorBody
```

**Async**

```python
result = await async_client.devices.with_raw_response.get_api_assets_v1()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DevicePage
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetApiAssetsV1ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>filter_</code> | <code>str \| None</code> | A SCIM-style filter expression restricting the items returned. See the Filtering section of the introduction for the operators and syntax; the filterable fields are listed per resource.<br><br>**Filterable fields**<br><br>- **string:** `assetTag`, `assignedTo.email`, `assignedTo.name`, `assignedTo.userId`, `assignedToEmail`, `createdBy.email`, `createdBy.name`, `createdBy.userId`, `description`, `deviceName`, `hardwareVendor`, `id`, `lastModifiedBy.email`, `lastModifiedBy.name`, `lastModifiedBy.userId`, `location.countryCode`, `location.id`, `location.name`, `locationName`, `modelName`, `netPriceCurrency`, `notes`, `osVersion`, `platform`, `serialNumber`, `status`, `supplier`<br>- **number:** `netPrice`<br>- **date:** `createdDtm`, `disposalDate`, `enrolledDtm`, `lastModifiedDtm`, `lastSyncDtm`, `lifespanExpirationDate`, `purchasedDate`, `warrantyExpirationDate`<br>- **boolean:** `deleted`, `isEncrypted`<br>- **custom fields:** `customFields.<name>`<br><br>**Filter examples**<br><br>- `hardwareVendor co "Dell"` — Devices whose vendor contains "Dell", e.g. "Dell Inc.", "Dell Boomi"<br>- `status eq "Deployed"` — Deployed devices<br>- `customFields.memoryGb gt 12` — Devices where the custom field "memoryGb" is greater than 12<br>- `not (lastSyncDtm pr)` — Devices with no last sync date<br>**Default**: <code>None</code> |
| <code>q</code> | <code>str \| None</code> | Free-text search across the resource's displayable fields.<br>**Default**: <code>None</code> |
| <code>since</code> | <code>RFC3339DateTime \| None</code> | Only return items modified at or after this ISO-8601 timestamp.<br>**Default**: <code>None</code> |
| <code>until</code> | <code>RFC3339DateTime \| None</code> | Only return items modified at or before this ISO-8601 timestamp.<br>**Default**: <code>None</code> |
| <code>after</code> | <code>str \| None</code> | Opaque pagination cursor supplied by SaaS Manager via the `link` response header and the `next` field.<br>**Default**: <code>None</code> |
| <code>limit</code> | <code>int \| None</code> | Maximum number of items to return per page (default 100, maximum 1000).<br>**Default**: <code>100</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](password1/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](password1/core/results.py)&#91;[DevicePage](password1/models/device_page.py), [GetApiAssetsV1ErrorBody](password1/errors/get_api_assets_v1_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[DevicePage](password1/models/device_page.py)</code> -- OK

**On `Failure`**: `error` is <code>[GetApiAssetsV1ErrorBody](password1/errors/get_api_assets_v1_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ErrorSaaSManagerApplicationsApi](password1/models/error_saa_s_manager_applications_api.py)</code> |
| 401, 403 | <code>[RawError](password1/core/results.py)</code> |
| anything unmapped | <code>[RawError](password1/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_api_assets_v1_by_id(id_: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[Device, GetApiAssetsV1ByIdErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Fetches a single device by its SaaS Manager ID.

**Required scope:** `Assets.Read` (Read-only access to devices)

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.devices.with_raw_response.get_api_assets_v1_by_id("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type Device
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetApiAssetsV1ByIdErrorBody
```

**Async**

```python
result = await async_client.devices.with_raw_response.get_api_assets_v1_by_id("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type Device
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetApiAssetsV1ByIdErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>str</code> | The device's SaaS Manager ID. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](password1/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](password1/core/results.py)&#91;[Device](password1/models/device.py), [GetApiAssetsV1ByIdErrorBody](password1/errors/get_api_assets_v1_by_id_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[Device](password1/models/device.py)</code> -- OK

**On `Failure`**: `error` is <code>[GetApiAssetsV1ByIdErrorBody](password1/errors/get_api_assets_v1_by_id_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 401, 403 | <code>[RawError](password1/core/results.py)</code> |
| 404 | <code>[ErrorSaaSManagerApplicationsApi](password1/models/error_saa_s_manager_applications_api.py)</code> |
| anything unmapped | <code>[RawError](password1/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_api_assets_v1_customfields(*, filter_: str | None = None, q: str | None = None, since: RFC3339DateTime | None = None, until: RFC3339DateTime | None = None, after: str | None = None, limit: int | None = 100, request_options: RequestOptionsOrDict | None = None) -> ApiResult[DeviceCustomFieldPage, GetApiAssetsV1CustomfieldsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns the device custom fields defined for your organization. Use the field
`lookupKey` values as the keys of the `customFields` object when creating or
updating a device.

**Required scope:** `Assets.Read` (Read-only access to devices)

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.devices.with_raw_response.get_api_assets_v1_customfields()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DeviceCustomFieldPage
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetApiAssetsV1CustomfieldsErrorBody
```

**Async**

```python
result = await async_client.devices.with_raw_response.get_api_assets_v1_customfields()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DeviceCustomFieldPage
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetApiAssetsV1CustomfieldsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>filter_</code> | <code>str \| None</code> | A SCIM-style filter expression restricting the items returned. See the Filtering section of the introduction for the operators and syntax; the filterable fields are listed per resource.<br>**Default**: <code>None</code> |
| <code>q</code> | <code>str \| None</code> | Free-text search across the resource's displayable fields.<br>**Default**: <code>None</code> |
| <code>since</code> | <code>RFC3339DateTime \| None</code> | Only return items modified at or after this ISO-8601 timestamp.<br>**Default**: <code>None</code> |
| <code>until</code> | <code>RFC3339DateTime \| None</code> | Only return items modified at or before this ISO-8601 timestamp.<br>**Default**: <code>None</code> |
| <code>after</code> | <code>str \| None</code> | Opaque pagination cursor supplied by SaaS Manager via the `link` response header and the `next` field.<br>**Default**: <code>None</code> |
| <code>limit</code> | <code>int \| None</code> | Maximum number of items to return per page (default 100, maximum 1000).<br>**Default**: <code>100</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](password1/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](password1/core/results.py)&#91;[DeviceCustomFieldPage](password1/models/device_custom_field_page.py), [GetApiAssetsV1CustomfieldsErrorBody](password1/errors/get_api_assets_v1_customfields_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[DeviceCustomFieldPage](password1/models/device_custom_field_page.py)</code> -- OK

**On `Failure`**: `error` is <code>[GetApiAssetsV1CustomfieldsErrorBody](password1/errors/get_api_assets_v1_customfields_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 401, 403 | <code>[RawError](password1/core/results.py)</code> |
| anything unmapped | <code>[RawError](password1/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def patch_api_assets_v1_by_id(id_: str, body: DevicePatch | DevicePatchDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[Device, PatchApiAssetsV1ByIdErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Partially updates a device: only the fields present in the request body are changed. Omitting
a field leaves it untouched, whereas sending an explicit `null` clears it. At least one
field must be supplied.

**Required scope:** `Assets.Write` (Write access to devices)

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.devices.with_raw_response.patch_api_assets_v1_by_id(
    "some example string",
    DevicePatch(
        status="Deployed",
        assigned_to_email="john.doe@example.com",
        location_name="London, UK",
        custom_fields={"user_department": "Engineering"},
    ),
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type Device
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PatchApiAssetsV1ByIdErrorBody
```

**Async**

```python
result = await async_client.devices.with_raw_response.patch_api_assets_v1_by_id(
    "some example string",
    DevicePatch(
        status="Deployed",
        assigned_to_email="john.doe@example.com",
        location_name="London, UK",
        custom_fields={"user_department": "Engineering"},
    ),
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type Device
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PatchApiAssetsV1ByIdErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>str</code> | The device's SaaS Manager ID. |
| <code>body</code> | <code>[DevicePatch](password1/models/device_patch.py) \| [DevicePatchDict](password1/models/device_patch.py)</code> | The request body. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](password1/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](password1/core/results.py)&#91;[Device](password1/models/device.py), [PatchApiAssetsV1ByIdErrorBody](password1/errors/patch_api_assets_v1_by_id_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[Device](password1/models/device.py)</code> -- OK

**On `Failure`**: `error` is <code>[PatchApiAssetsV1ByIdErrorBody](password1/errors/patch_api_assets_v1_by_id_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404 | <code>[ErrorSaaSManagerApplicationsApi](password1/models/error_saa_s_manager_applications_api.py)</code> |
| 401, 403 | <code>[RawError](password1/core/results.py)</code> |
| anything unmapped | <code>[RawError](password1/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def put_api_assets_v1_by_id(id_: str, body: Device | DeviceDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[Device, PutApiAssetsV1ByIdErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a new device, or fully replaces an existing one when an ID is supplied (in the route
or in the body). When creating, `hardwareVendor` and `modelName` are required.
Assign the device to a person with `assignedToEmail` and to a location with
`locationName` (a location is created if needed). `netPrice` is converted to your
base currency.

**Required scope:** `Assets.Write` (Write access to devices)

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.devices.with_raw_response.put_api_assets_v1_by_id("some example string", Device())
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type Device
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PutApiAssetsV1ByIdErrorBody
```

**Async**

```python
result = await async_client.devices.with_raw_response.put_api_assets_v1_by_id("some example string", Device())
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type Device
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PutApiAssetsV1ByIdErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>str</code> | Optional SaaS Manager device ID to replace. If omitted a new device is created. |
| <code>body</code> | <code>[Device](password1/models/device.py) \| [DeviceDict](password1/models/device.py)</code> | The request body. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](password1/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](password1/core/results.py)&#91;[Device](password1/models/device.py), [PutApiAssetsV1ByIdErrorBody](password1/errors/put_api_assets_v1_by_id_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[Device](password1/models/device.py)</code> -- OK

**On `Failure`**: `error` is <code>[PutApiAssetsV1ByIdErrorBody](password1/errors/put_api_assets_v1_by_id_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404 | <code>[ErrorSaaSManagerApplicationsApi](password1/models/error_saa_s_manager_applications_api.py)</code> |
| 401, 403 | <code>[RawError](password1/core/results.py)</code> |
| anything unmapped | <code>[RawError](password1/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Files

> Source: [Files](password1/apis/files.py)

<details>
<summary><code>def download_file_by_id(vault_uuid: UUID, item_uuid: UUID, file_uuid: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[FileResponse, DownloadFileByIdErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Send a `GET` request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.files.with_raw_response.download_file_by_id(
    UUID("00000000-0000-0000-0000-000000000000"), UUID("00000000-0000-0000-0000-000000000000"), "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type FileResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DownloadFileByIdErrorBody
```

**Async**

```python
result = await async_client.files.with_raw_response.download_file_by_id(
    UUID("00000000-0000-0000-0000-000000000000"), UUID("00000000-0000-0000-0000-000000000000"), "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type AsyncFileResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DownloadFileByIdErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>vault_uuid</code> | <code>UUID</code> | The UUID of the Vault the item is in |
| <code>item_uuid</code> | <code>UUID</code> | The UUID of the Item the File is in |
| <code>file_uuid</code> | <code>str</code> | UUID of the file to get content from |
| <code>request_options</code> | <code>[RequestOptionsOrDict](password1/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](password1/core/results.py)&#91;FileResponse, [DownloadFileByIdErrorBody](password1/errors/download_file_by_id_error.py)&#93;</code>

**On `Success`**: `payload` is <code>FileResponse</code>, its body not yet read -- Success

**On `Failure`**: `error` is <code>[DownloadFileByIdErrorBody](password1/errors/download_file_by_id_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 401, 404 | <code>[ErrorResponse](password1/models/error_response.py)</code> |
| anything unmapped | <code>[RawError](password1/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_details_of_file_by_id(vault_uuid: UUID, item_uuid: UUID, file_uuid: UUID, *, inline_files: bool | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[File, GetDetailsOfFileByIdErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Send a `GET` request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.files.with_raw_response.get_details_of_file_by_id(
    UUID("00000000-0000-0000-0000-000000000000"),
    UUID("00000000-0000-0000-0000-000000000000"),
    UUID("00000000-0000-0000-0000-000000000000"),
    inline_files=True,
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type File
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetDetailsOfFileByIdErrorBody
```

**Async**

```python
result = await async_client.files.with_raw_response.get_details_of_file_by_id(
    UUID("00000000-0000-0000-0000-000000000000"),
    UUID("00000000-0000-0000-0000-000000000000"),
    UUID("00000000-0000-0000-0000-000000000000"),
    inline_files=True,
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type File
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetDetailsOfFileByIdErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>vault_uuid</code> | <code>UUID</code> | The UUID of the Vault to fetch Item from |
| <code>item_uuid</code> | <code>UUID</code> | The UUID of the Item to fetch File from |
| <code>file_uuid</code> | <code>UUID</code> | The UUID of the File to fetch |
| <code>inline_files</code> | <code>bool \| None</code> | Tells server to return the base64-encoded file contents in the response.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](password1/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](password1/core/results.py)&#91;[File](password1/models/file.py), [GetDetailsOfFileByIdErrorBody](password1/errors/get_details_of_file_by_id_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[File](password1/models/file.py)</code> -- OK

**On `Failure`**: `error` is <code>[GetDetailsOfFileByIdErrorBody](password1/errors/get_details_of_file_by_id_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 401, 403, 404, 413 | <code>[ErrorResponse](password1/models/error_response.py)</code> |
| anything unmapped | <code>[RawError](password1/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_item_files(vault_uuid: UUID, item_uuid: UUID, *, inline_files: bool | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[list[File], GetItemFilesErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Send a `GET` request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.files.with_raw_response.get_item_files(
    UUID("00000000-0000-0000-0000-000000000000"), UUID("00000000-0000-0000-0000-000000000000"), inline_files=True
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type list[File]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetItemFilesErrorBody
```

**Async**

```python
result = await async_client.files.with_raw_response.get_item_files(
    UUID("00000000-0000-0000-0000-000000000000"), UUID("00000000-0000-0000-0000-000000000000"), inline_files=True
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type list[File]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetItemFilesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>vault_uuid</code> | <code>UUID</code> | The UUID of the Vault to fetch Items from |
| <code>item_uuid</code> | <code>UUID</code> | The UUID of the Item to fetch files from |
| <code>inline_files</code> | <code>bool \| None</code> | Tells server to return the base64-encoded file contents in the response.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](password1/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](password1/core/results.py)&#91;list&#91;[File](password1/models/file.py)&#93;, [GetItemFilesErrorBody](password1/errors/get_item_files_error.py)&#93;</code>

**On `Success`**: `payload` is <code>list&#91;[File](password1/models/file.py)&#93;</code> -- OK

**On `Failure`**: `error` is <code>[GetItemFilesErrorBody](password1/errors/get_item_files_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 401, 404, 413 | <code>[ErrorResponse](password1/models/error_response.py)</code> |
| anything unmapped | <code>[RawError](password1/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_file_by_id(vault_uuid: UUID, item_uuid: UUID, file_uuid: UUID, *, inline_files: bool | None = False, request_options: RequestOptionsOrDict | None = None) -> ApiResult[File, GetFileByIdErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns the metadata for a specific file attached to an item within the specified vault.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.files.with_raw_response.get_file_by_id(
    UUID("00000000-0000-0000-0000-000000000000"),
    UUID("00000000-0000-0000-0000-000000000000"),
    UUID("00000000-0000-0000-0000-000000000000"),
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type File
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetFileByIdErrorBody
```

**Async**

```python
result = await async_client.files.with_raw_response.get_file_by_id(
    UUID("00000000-0000-0000-0000-000000000000"),
    UUID("00000000-0000-0000-0000-000000000000"),
    UUID("00000000-0000-0000-0000-000000000000"),
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type File
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetFileByIdErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>vault_uuid</code> | <code>UUID</code> | The UUID of the vault. |
| <code>item_uuid</code> | <code>UUID</code> | The UUID of the item. |
| <code>file_uuid</code> | <code>UUID</code> | The UUID of the file. |
| <code>inline_files</code> | <code>bool \| None</code> | When set to true, file content is included inline in the response.<br>**Default**: <code>False</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](password1/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](password1/core/results.py)&#91;[File](password1/models/file.py), [GetFileByIdErrorBody](password1/errors/get_file_by_id_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[File](password1/models/file.py)</code> -- Successfully retrieved file details

**On `Failure`**: `error` is <code>[GetFileByIdErrorBody](password1/errors/get_file_by_id_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 401, 404 | <code>[Error1PasswordConnectActivityApi](password1/models/error1_password_connect_activity_api.py)</code> |
| anything unmapped | <code>[RawError](password1/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_file_content(vault_uuid: UUID, item_uuid: UUID, file_uuid: UUID, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[FileResponse, GetFileContentErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns the raw content of a specific file attached to an item within the specified vault. The response is the binary file content.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.files.with_raw_response.get_file_content(
    UUID("00000000-0000-0000-0000-000000000000"),
    UUID("00000000-0000-0000-0000-000000000000"),
    UUID("00000000-0000-0000-0000-000000000000"),
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type FileResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetFileContentErrorBody
```

**Async**

```python
result = await async_client.files.with_raw_response.get_file_content(
    UUID("00000000-0000-0000-0000-000000000000"),
    UUID("00000000-0000-0000-0000-000000000000"),
    UUID("00000000-0000-0000-0000-000000000000"),
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type AsyncFileResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetFileContentErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>vault_uuid</code> | <code>UUID</code> | The UUID of the vault. |
| <code>item_uuid</code> | <code>UUID</code> | The UUID of the item. |
| <code>file_uuid</code> | <code>UUID</code> | The UUID of the file. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](password1/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](password1/core/results.py)&#91;FileResponse, [GetFileContentErrorBody](password1/errors/get_file_content_error.py)&#93;</code>

**On `Success`**: `payload` is <code>FileResponse</code>, its body not yet read -- Successfully retrieved file content

**On `Failure`**: `error` is <code>[GetFileContentErrorBody](password1/errors/get_file_content_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 401, 404 | <code>[Error1PasswordConnectActivityApi](password1/models/error1_password_connect_activity_api.py)</code> |
| anything unmapped | <code>[RawError](password1/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_files(vault_uuid: UUID, item_uuid: UUID, *, inline_files: bool | None = False, request_options: RequestOptionsOrDict | None = None) -> ApiResult[list[File], ListFilesErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns a list of all files attached to the specified item within the given vault. Each file entry includes its unique identifier, name, size, and content path.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.files.with_raw_response.list_files(
    UUID("00000000-0000-0000-0000-000000000000"), UUID("00000000-0000-0000-0000-000000000000")
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type list[File]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListFilesErrorBody
```

**Async**

```python
result = await async_client.files.with_raw_response.list_files(
    UUID("00000000-0000-0000-0000-000000000000"), UUID("00000000-0000-0000-0000-000000000000")
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type list[File]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListFilesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>vault_uuid</code> | <code>UUID</code> | The UUID of the vault. |
| <code>item_uuid</code> | <code>UUID</code> | The UUID of the item. |
| <code>inline_files</code> | <code>bool \| None</code> | When set to true, file content is included inline in the response.<br>**Default**: <code>False</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](password1/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](password1/core/results.py)&#91;list&#91;[File](password1/models/file.py)&#93;, [ListFilesErrorBody](password1/errors/list_files_error.py)&#93;</code>

**On `Success`**: `payload` is <code>list&#91;[File](password1/models/file.py)&#93;</code> -- Successfully retrieved files

**On `Failure`**: `error` is <code>[ListFilesErrorBody](password1/errors/list_files_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 401, 404 | <code>[Error1PasswordConnectActivityApi](password1/models/error1_password_connect_activity_api.py)</code> |
| anything unmapped | <code>[RawError](password1/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Health

> Source: [Health](password1/apis/health.py)

<details>
<summary><code>def get_heartbeat(*, request_options: RequestOptionsOrDict | None = None) -> ApiResult[str, RawError]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Send a `GET` request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.health.with_raw_response.get_heartbeat()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type str
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

**Async**

```python
result = await async_client.health.with_raw_response.get_heartbeat()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type str
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>request_options</code> | <code>[RequestOptionsOrDict](password1/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](password1/core/results.py)&#91;str, [RawError](password1/core/results.py)&#93;</code>

**On `Success`**: `payload` is <code>str</code> -- OK

**On `Failure`**: `error` is <code>[RawError](password1/core/results.py)</code>

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_server_health(*, request_options: RequestOptionsOrDict | None = None) -> ApiResult[HealthResponse, RawError]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Send a `GET` request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.health.with_raw_response.get_server_health()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type HealthResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

**Async**

```python
result = await async_client.health.with_raw_response.get_server_health()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type HealthResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>request_options</code> | <code>[RequestOptionsOrDict](password1/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](password1/core/results.py)&#91;[HealthResponse](password1/models/health_response.py), [RawError](password1/core/results.py)&#93;</code>

**On `Success`**: `payload` is <code>[HealthResponse](password1/models/health_response.py)</code> -- OK

**On `Failure`**: `error` is <code>[RawError](password1/core/results.py)</code>

</dd>
</dl>

</dd>
</dl>

</details>

## Introspection

> Source: [Introspection](password1/apis/introspection.py)

<details>
<summary><code>def introspect_token(*, request_options: RequestOptionsOrDict | None = None) -> ApiResult[TokenIntrospection, IntrospectTokenErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns information about the token used for authentication, including its UUID, features, and the account it belongs to.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.introspection.with_raw_response.introspect_token()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type TokenIntrospection
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type IntrospectTokenErrorBody
```

**Async**

```python
result = await async_client.introspection.with_raw_response.introspect_token()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type TokenIntrospection
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type IntrospectTokenErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>request_options</code> | <code>[RequestOptionsOrDict](password1/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](password1/core/results.py)&#91;[TokenIntrospection](password1/models/token_introspection.py), [IntrospectTokenErrorBody](password1/errors/introspect_token_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[TokenIntrospection](password1/models/token_introspection.py)</code> -- Successfully retrieved token information

**On `Failure`**: `error` is <code>[IntrospectTokenErrorBody](password1/errors/introspect_token_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 401 | <code>[Error1PasswordEventsAuditEventsApi](password1/models/error1_password_events_audit_events_api.py)</code> |
| anything unmapped | <code>[RawError](password1/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## ItemUsages

> Source: [ItemUsages](password1/apis/item_usages.py)

<details>
<summary><code>def list_item_usages_v2(body: EventRequest | EventRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ItemUsageResponse, ListItemUsagesV2ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns information about items in shared vaults that have been modified, accessed, or used. Each record includes the name and IP address of the user who accessed the item, when the item was accessed, the action performed, the vault where the item is stored, and item details. The request must include either a cursor from a previous response or a ResetCursor object with a start time.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.item_usages.with_raw_response.list_item_usages_v2(EventRequest())
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ItemUsageResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListItemUsagesV2ErrorBody
```

**Async**

```python
result = await async_client.item_usages.with_raw_response.list_item_usages_v2(EventRequest())
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ItemUsageResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListItemUsagesV2ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[EventRequest](password1/models/event_request.py) \| [EventRequestDict](password1/models/event_request.py)</code> | The request body. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](password1/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](password1/core/results.py)&#91;[ItemUsageResponse](password1/models/item_usage_response.py), [ListItemUsagesV2ErrorBody](password1/errors/list_item_usages_v2_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ItemUsageResponse](password1/models/item_usage_response.py)</code> -- Successfully retrieved item usages

**On `Failure`**: `error` is <code>[ListItemUsagesV2ErrorBody](password1/errors/list_item_usages_v2_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 401, 429 | <code>[Error1PasswordEventsAuditEventsApi](password1/models/error1_password_events_audit_events_api.py)</code> |
| anything unmapped | <code>[RawError](password1/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Items

> Source: [Items](password1/apis/items.py)

<details>
<summary><code>def create_vault_item(vault_uuid: str, *, body: FullItem | FullItemDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[FullItem, CreateVaultItemErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Send a `POST` request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.items.with_raw_response.create_vault_item("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type FullItem
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateVaultItemErrorBody
```

**Async**

```python
result = await async_client.items.with_raw_response.create_vault_item("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type FullItem
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateVaultItemErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>vault_uuid</code> | <code>str</code> | The UUID of the Vault to create an Item in |
| <code>body</code> | <code>[FullItem](password1/models/full_item.py) \| [FullItemDict](password1/models/full_item.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](password1/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](password1/core/results.py)&#91;[FullItem](password1/models/full_item.py), [CreateVaultItemErrorBody](password1/errors/create_vault_item_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[FullItem](password1/models/full_item.py)</code> -- OK

**On `Failure`**: `error` is <code>[CreateVaultItemErrorBody](password1/errors/create_vault_item_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 404 | <code>[ErrorResponse](password1/models/error_response.py)</code> |
| anything unmapped | <code>[RawError](password1/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_vault_item(vault_uuid: str, item_uuid: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DeleteVaultItemErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Send a `DELETE` request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.items.with_raw_response.delete_vault_item("some example string", "some example string")
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteVaultItemErrorBody
```

**Async**

```python
result = await async_client.items.with_raw_response.delete_vault_item("some example string", "some example string")
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteVaultItemErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>vault_uuid</code> | <code>str</code> | The UUID of the Vault the item is in |
| <code>item_uuid</code> | <code>str</code> | The UUID of the Item to update |
| <code>request_options</code> | <code>[RequestOptionsOrDict](password1/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](password1/core/results.py)&#91;None, [DeleteVaultItemErrorBody](password1/errors/delete_vault_item_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DeleteVaultItemErrorBody](password1/errors/delete_vault_item_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 401, 403, 404 | <code>[ErrorResponse](password1/models/error_response.py)</code> |
| anything unmapped | <code>[RawError](password1/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_vault_item_by_id(vault_uuid: str, item_uuid: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[FullItem, GetVaultItemByIdErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Send a `GET` request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.items.with_raw_response.get_vault_item_by_id("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type FullItem
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetVaultItemByIdErrorBody
```

**Async**

```python
result = await async_client.items.with_raw_response.get_vault_item_by_id("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type FullItem
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetVaultItemByIdErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>vault_uuid</code> | <code>str</code> | The UUID of the Vault to fetch Item from |
| <code>item_uuid</code> | <code>str</code> | The UUID of the Item to fetch |
| <code>request_options</code> | <code>[RequestOptionsOrDict](password1/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](password1/core/results.py)&#91;[FullItem](password1/models/full_item.py), [GetVaultItemByIdErrorBody](password1/errors/get_vault_item_by_id_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[FullItem](password1/models/full_item.py)</code> -- OK

**On `Failure`**: `error` is <code>[GetVaultItemByIdErrorBody](password1/errors/get_vault_item_by_id_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 401, 403, 404 | <code>[ErrorResponse](password1/models/error_response.py)</code> |
| anything unmapped | <code>[RawError](password1/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_vault_items(vault_uuid: str, *, filter_: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[list[Item1PasswordConnectItemsApi], GetVaultItemsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Send a `GET` request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.items.with_raw_response.get_vault_items("some example string", filter_="title eq \"Some Item Name\"")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type list[Item1PasswordConnectItemsApi]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetVaultItemsErrorBody
```

**Async**

```python
result = await async_client.items.with_raw_response.get_vault_items(
    "some example string", filter_="title eq \"Some Item Name\""
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type list[Item1PasswordConnectItemsApi]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetVaultItemsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>vault_uuid</code> | <code>str</code> | The UUID of the Vault to fetch Items from |
| <code>filter_</code> | <code>str \| None</code> | Filter the Item collection based on Item name using SCIM eq filter<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](password1/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](password1/core/results.py)&#91;list&#91;[Item1PasswordConnectItemsApi](password1/models/item1_password_connect_items_api.py)&#93;, [GetVaultItemsErrorBody](password1/errors/get_vault_items_error.py)&#93;</code>

**On `Success`**: `payload` is <code>list&#91;[Item1PasswordConnectItemsApi](password1/models/item1_password_connect_items_api.py)&#93;</code> -- OK

**On `Failure`**: `error` is <code>[GetVaultItemsErrorBody](password1/errors/get_vault_items_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 401, 404 | <code>[ErrorResponse](password1/models/error_response.py)</code> |
| anything unmapped | <code>[RawError](password1/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def patch_vault_item(vault_uuid: str, item_uuid: str, *, body: list[Patch | PatchDict] | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[FullItem, PatchVaultItemErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Applies a modified RFC6902 JSON Patch document to an Item or ItemField. This endpoint only supports `add`, `remove` and `replace` operations.

When modifying a specific ItemField, the ItemField's ID in the `path` attribute of the operation object: `/fields/{fieldId}`

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.items.with_raw_response.patch_vault_item(
    "some example string",
    "some example string",
    body=[
        Patch(
            op=Op.REPLACE,
            path="/",
            value={
                "title": "New Title",
                "favorite": True,
                "tags": ["tag1", "tag2"],
                "...": "Any attr from FullItem schema",
            },
        ),
    ],
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type FullItem
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PatchVaultItemErrorBody
```

**Async**

```python
result = await async_client.items.with_raw_response.patch_vault_item(
    "some example string",
    "some example string",
    body=[
        Patch(
            op=Op.REPLACE,
            path="/",
            value={
                "title": "New Title",
                "favorite": True,
                "tags": ["tag1", "tag2"],
                "...": "Any attr from FullItem schema",
            },
        ),
    ],
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type FullItem
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PatchVaultItemErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>vault_uuid</code> | <code>str</code> | The UUID of the Vault the item is in |
| <code>item_uuid</code> | <code>str</code> | The UUID of the Item to update |
| <code>body</code> | <code>list&#91;[Patch](password1/models/patch.py) \| [PatchDict](password1/models/patch.py)&#93; \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](password1/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](password1/core/results.py)&#91;[FullItem](password1/models/full_item.py), [PatchVaultItemErrorBody](password1/errors/patch_vault_item_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[FullItem](password1/models/full_item.py)</code> -- OK - Item updated. If no Patch operations were provided, Item is unmodified.

**On `Failure`**: `error` is <code>[PatchVaultItemErrorBody](password1/errors/patch_vault_item_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 401, 403, 404 | <code>[ErrorResponse](password1/models/error_response.py)</code> |
| anything unmapped | <code>[RawError](password1/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_vault_item(vault_uuid: str, item_uuid: str, *, body: FullItem | FullItemDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[FullItem, UpdateVaultItemErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Send a `PUT` request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.items.with_raw_response.update_vault_item("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type FullItem
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateVaultItemErrorBody
```

**Async**

```python
result = await async_client.items.with_raw_response.update_vault_item("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type FullItem
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateVaultItemErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>vault_uuid</code> | <code>str</code> | The UUID of the Item's Vault |
| <code>item_uuid</code> | <code>str</code> | The UUID of the Item to update |
| <code>body</code> | <code>[FullItem](password1/models/full_item.py) \| [FullItemDict](password1/models/full_item.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](password1/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](password1/core/results.py)&#91;[FullItem](password1/models/full_item.py), [UpdateVaultItemErrorBody](password1/errors/update_vault_item_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[FullItem](password1/models/full_item.py)</code> -- OK

**On `Failure`**: `error` is <code>[UpdateVaultItemErrorBody](password1/errors/update_vault_item_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 404 | <code>[ErrorResponse](password1/models/error_response.py)</code> |
| anything unmapped | <code>[RawError](password1/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def create_item(vault_uuid: UUID, body: FullItem | FullItemDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[FullItem, CreateItemErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a new item in the specified vault. The request body must include a FullItem object containing the information needed to create the item, including the vault reference, category, title, and fields.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.items.with_raw_response.create_item(
    UUID("00000000-0000-0000-0000-000000000000"),
    FullItem(vault=Vault1PasswordConnectItemsApi(id="some example string"), category=Category.LOGIN),
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type FullItem
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateItemErrorBody
```

**Async**

```python
result = await async_client.items.with_raw_response.create_item(
    UUID("00000000-0000-0000-0000-000000000000"),
    FullItem(vault=Vault1PasswordConnectItemsApi(id="some example string"), category=Category.LOGIN),
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type FullItem
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateItemErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>vault_uuid</code> | <code>UUID</code> | The UUID of the vault. |
| <code>body</code> | <code>[FullItem](password1/models/full_item.py) \| [FullItemDict](password1/models/full_item.py)</code> | The request body. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](password1/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](password1/core/results.py)&#91;[FullItem](password1/models/full_item.py), [CreateItemErrorBody](password1/errors/create_item_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[FullItem](password1/models/full_item.py)</code> -- Successfully created item

**On `Failure`**: `error` is <code>[CreateItemErrorBody](password1/errors/create_item_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 404 | <code>[Error1PasswordConnectActivityApi](password1/models/error1_password_connect_activity_api.py)</code> |
| anything unmapped | <code>[RawError](password1/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_item(vault_uuid: UUID, item_uuid: UUID, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DeleteItemErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Permanently deletes an item identified by its UUID from the specified vault. This action cannot be undone.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.items.with_raw_response.delete_item(
    UUID("00000000-0000-0000-0000-000000000000"), UUID("00000000-0000-0000-0000-000000000000")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteItemErrorBody
```

**Async**

```python
result = await async_client.items.with_raw_response.delete_item(
    UUID("00000000-0000-0000-0000-000000000000"), UUID("00000000-0000-0000-0000-000000000000")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteItemErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>vault_uuid</code> | <code>UUID</code> | The UUID of the vault. |
| <code>item_uuid</code> | <code>UUID</code> | The UUID of the item. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](password1/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](password1/core/results.py)&#91;None, [DeleteItemErrorBody](password1/errors/delete_item_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DeleteItemErrorBody](password1/errors/delete_item_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 401, 404 | <code>[Error1PasswordConnectActivityApi](password1/models/error1_password_connect_activity_api.py)</code> |
| anything unmapped | <code>[RawError](password1/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_item_by_id(vault_uuid: UUID, item_uuid: UUID, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[FullItem, GetItemByIdErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns the full details of an item identified by its UUID within the specified vault. This includes all fields, sections, URLs, and associated metadata.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.items.with_raw_response.get_item_by_id(
    UUID("00000000-0000-0000-0000-000000000000"), UUID("00000000-0000-0000-0000-000000000000")
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type FullItem
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetItemByIdErrorBody
```

**Async**

```python
result = await async_client.items.with_raw_response.get_item_by_id(
    UUID("00000000-0000-0000-0000-000000000000"), UUID("00000000-0000-0000-0000-000000000000")
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type FullItem
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetItemByIdErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>vault_uuid</code> | <code>UUID</code> | The UUID of the vault. |
| <code>item_uuid</code> | <code>UUID</code> | The UUID of the item. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](password1/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](password1/core/results.py)&#91;[FullItem](password1/models/full_item.py), [GetItemByIdErrorBody](password1/errors/get_item_by_id_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[FullItem](password1/models/full_item.py)</code> -- Successfully retrieved item details

**On `Failure`**: `error` is <code>[GetItemByIdErrorBody](password1/errors/get_item_by_id_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 401, 404 | <code>[Error1PasswordConnectActivityApi](password1/models/error1_password_connect_activity_api.py)</code> |
| anything unmapped | <code>[RawError](password1/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_items(vault_uuid: UUID, *, filter_: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[list[Item1PasswordConnectItemsApi], ListItemsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns a list of items stored in the specified vault. Results can be filtered by title using the filter query parameter. Each returned item includes basic metadata but not the full item details or field values.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.items.with_raw_response.list_items(UUID("00000000-0000-0000-0000-000000000000"))
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type list[Item1PasswordConnectItemsApi]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListItemsErrorBody
```

**Async**

```python
result = await async_client.items.with_raw_response.list_items(UUID("00000000-0000-0000-0000-000000000000"))
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type list[Item1PasswordConnectItemsApi]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListItemsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>vault_uuid</code> | <code>UUID</code> | The UUID of the vault. |
| <code>filter_</code> | <code>str \| None</code> | A SCIM-style filter to narrow results. For example, use title eq "Example" to filter items by title.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](password1/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](password1/core/results.py)&#91;list&#91;[Item1PasswordConnectItemsApi](password1/models/item1_password_connect_items_api.py)&#93;, [ListItemsErrorBody](password1/errors/list_items_error.py)&#93;</code>

**On `Success`**: `payload` is <code>list&#91;[Item1PasswordConnectItemsApi](password1/models/item1_password_connect_items_api.py)&#93;</code> -- Successfully retrieved items

**On `Failure`**: `error` is <code>[ListItemsErrorBody](password1/errors/list_items_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 401, 404 | <code>[Error1PasswordConnectActivityApi](password1/models/error1_password_connect_activity_api.py)</code> |
| anything unmapped | <code>[RawError](password1/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def patch_item(vault_uuid: UUID, item_uuid: UUID, body: list[JsonPatch | JsonPatchDict], *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[FullItem, PatchItemErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Applies an add, remove, or replace operation on an item or the fields of an item using the RFC6902 JSON Patch document standard. This allows partial updates to items without replacing the entire object.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.items.with_raw_response.patch_item(
    UUID("00000000-0000-0000-0000-000000000000"),
    UUID("00000000-0000-0000-0000-000000000000"),
    [JsonPatch(op=OpJsonPatch.ADD, path="some example string")],
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type FullItem
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PatchItemErrorBody
```

**Async**

```python
result = await async_client.items.with_raw_response.patch_item(
    UUID("00000000-0000-0000-0000-000000000000"),
    UUID("00000000-0000-0000-0000-000000000000"),
    [JsonPatch(op=OpJsonPatch.ADD, path="some example string")],
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type FullItem
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PatchItemErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>vault_uuid</code> | <code>UUID</code> | The UUID of the vault. |
| <code>item_uuid</code> | <code>UUID</code> | The UUID of the item. |
| <code>body</code> | <code>list&#91;[JsonPatch](password1/models/json_patch.py) \| [JsonPatchDict](password1/models/json_patch.py)&#93;</code> | The request body. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](password1/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](password1/core/results.py)&#91;[FullItem](password1/models/full_item.py), [PatchItemErrorBody](password1/errors/patch_item_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[FullItem](password1/models/full_item.py)</code> -- Successfully updated item

**On `Failure`**: `error` is <code>[PatchItemErrorBody](password1/errors/patch_item_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 404 | <code>[Error1PasswordConnectActivityApi](password1/models/error1_password_connect_activity_api.py)</code> |
| anything unmapped | <code>[RawError](password1/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def replace_item(vault_uuid: UUID, item_uuid: UUID, body: FullItem | FullItemDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[FullItem, ReplaceItemErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Replaces an entire item with new fields and values in the specified vault. The request body must include a complete FullItem object that will replace the existing item.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.items.with_raw_response.replace_item(
    UUID("00000000-0000-0000-0000-000000000000"),
    UUID("00000000-0000-0000-0000-000000000000"),
    FullItem(vault=Vault1PasswordConnectItemsApi(id="some example string"), category=Category.LOGIN),
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type FullItem
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ReplaceItemErrorBody
```

**Async**

```python
result = await async_client.items.with_raw_response.replace_item(
    UUID("00000000-0000-0000-0000-000000000000"),
    UUID("00000000-0000-0000-0000-000000000000"),
    FullItem(vault=Vault1PasswordConnectItemsApi(id="some example string"), category=Category.LOGIN),
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type FullItem
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ReplaceItemErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>vault_uuid</code> | <code>UUID</code> | The UUID of the vault. |
| <code>item_uuid</code> | <code>UUID</code> | The UUID of the item. |
| <code>body</code> | <code>[FullItem](password1/models/full_item.py) \| [FullItemDict](password1/models/full_item.py)</code> | The request body. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](password1/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](password1/core/results.py)&#91;[FullItem](password1/models/full_item.py), [ReplaceItemErrorBody](password1/errors/replace_item_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[FullItem](password1/models/full_item.py)</code> -- Successfully replaced item

**On `Failure`**: `error` is <code>[ReplaceItemErrorBody](password1/errors/replace_item_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 404 | <code>[Error1PasswordConnectActivityApi](password1/models/error1_password_connect_activity_api.py)</code> |
| anything unmapped | <code>[RawError](password1/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Metrics

> Source: [Metrics](password1/apis/metrics.py)

<details>
<summary><code>def get_prometheus_metrics(*, request_options: RequestOptionsOrDict | None = None) -> ApiResult[str, RawError]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

See Prometheus documentation for a complete data model.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.metrics.with_raw_response.get_prometheus_metrics()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type str
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

**Async**

```python
result = await async_client.metrics.with_raw_response.get_prometheus_metrics()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type str
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>request_options</code> | <code>[RequestOptionsOrDict](password1/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](password1/core/results.py)&#91;str, [RawError](password1/core/results.py)&#93;</code>

**On `Success`**: `payload` is <code>str</code> -- Successfully returned Prometheus metrics

**On `Failure`**: `error` is <code>[RawError](password1/core/results.py)</code>

</dd>
</dl>

</dd>
</dl>

</details>

## People

> Source: [People](password1/apis/people.py)

<details>
<summary><code>def get_api_people_v1(*, filter_: str | None = None, q: str | None = None, since: RFC3339DateTime | None = None, until: RFC3339DateTime | None = None, after: str | None = None, limit: int | None = 100, request_options: RequestOptionsOrDict | None = None) -> ApiResult[PersonPage, GetApiPeopleV1ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns a paginated list of the people in your organization. Use `filter` and
`q` to narrow the results, and follow the `next` link (also provided in the
`link` response header) to page through large result sets.

**Required scope:** `People.Read` (Read-only access to people and teams)

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.people.with_raw_response.get_api_people_v1()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type PersonPage
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetApiPeopleV1ErrorBody
```

**Async**

```python
result = await async_client.people.with_raw_response.get_api_people_v1()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type PersonPage
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetApiPeopleV1ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>filter_</code> | <code>str \| None</code> | A SCIM-style filter expression restricting the items returned. See the Filtering section of the introduction for the operators and syntax; the filterable fields are listed per resource.<br><br>**Filterable fields**<br><br>- **string:** `aliases`, `costCenter`, `costCenterId`, `createdBy.email`, `createdBy.name`, `createdBy.userId`, `email`, `employeeId`, `firstName`, `id`, `jobTitle`, `lastModifiedBy.email`, `lastModifiedBy.name`, `lastModifiedBy.userId`, `lastName`, `location`, `locationCountryCode`, `locationId`, `locationTimezone`, `loginName`, `organizationalUnit`, `personType`, `personalAddress.city`, `personalAddress.countryCode`, `personalAddress.stateOrProvince`, `personalAddress.streetAddress1`, `personalAddress.streetAddress2`, `personalAddress.zipOrPostalCode`, `phoneNumber`, `status`, `teams[id]`, `teams[name]`, `timezone`<br>- **date:** `createdDtm`, `lastModifiedDtm`, `leavingDate`, `startDate`<br>- **custom fields:** `customFields.<name>`<br><br>**Filter examples**<br><br>- `email eq "john.doe@example.com"` — The person with this email address<br>- `firstName sw "Jan"` — People whose first name starts with "Jan"<br>- `teams[name eq "Developers"]` — People in the Developers team<br>- `not (leavingDate pr)` — People with no leaving date<br>- `status eq "Active" and lastModifiedDtm ge "2024-01-01"` — Active people modified on or after 1 Jan 2024<br>**Default**: <code>None</code> |
| <code>q</code> | <code>str \| None</code> | Free-text search across the resource's displayable fields.<br>**Default**: <code>None</code> |
| <code>since</code> | <code>RFC3339DateTime \| None</code> | Only return items modified at or after this ISO-8601 timestamp.<br>**Default**: <code>None</code> |
| <code>until</code> | <code>RFC3339DateTime \| None</code> | Only return items modified at or before this ISO-8601 timestamp.<br>**Default**: <code>None</code> |
| <code>after</code> | <code>str \| None</code> | Opaque pagination cursor supplied by SaaS Manager via the `link` response header and the `next` field.<br>**Default**: <code>None</code> |
| <code>limit</code> | <code>int \| None</code> | Maximum number of items to return per page (default 100, maximum 1000).<br>**Default**: <code>100</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](password1/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](password1/core/results.py)&#91;[PersonPage](password1/models/person_page.py), [GetApiPeopleV1ErrorBody](password1/errors/get_api_people_v1_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[PersonPage](password1/models/person_page.py)</code> -- OK

**On `Failure`**: `error` is <code>[GetApiPeopleV1ErrorBody](password1/errors/get_api_people_v1_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ErrorSaaSManagerApplicationsApi](password1/models/error_saa_s_manager_applications_api.py)</code> |
| 401, 403 | <code>[RawError](password1/core/results.py)</code> |
| anything unmapped | <code>[RawError](password1/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_api_people_v1_by_id(id_: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[Person, GetApiPeopleV1ByIdErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Fetches a single person by their SaaS Manager ID (a UUID) or by email address. If an email
address matches more than one person a 409 Conflict is returned.

**Required scope:** `People.Read` (Read-only access to people and teams)

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.people.with_raw_response.get_api_people_v1_by_id("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type Person
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetApiPeopleV1ByIdErrorBody
```

**Async**

```python
result = await async_client.people.with_raw_response.get_api_people_v1_by_id("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type Person
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetApiPeopleV1ByIdErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>str</code> | The person's SaaS Manager ID (UUID) or an email address. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](password1/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](password1/core/results.py)&#91;[Person](password1/models/person.py), [GetApiPeopleV1ByIdErrorBody](password1/errors/get_api_people_v1_by_id_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[Person](password1/models/person.py)</code> -- OK

**On `Failure`**: `error` is <code>[GetApiPeopleV1ByIdErrorBody](password1/errors/get_api_people_v1_by_id_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 401, 403 | <code>[RawError](password1/core/results.py)</code> |
| 404, 409 | <code>[ErrorSaaSManagerApplicationsApi](password1/models/error_saa_s_manager_applications_api.py)</code> |
| anything unmapped | <code>[RawError](password1/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_api_people_v1_by_id_apps(id_: str, *, filter_: str | None = None, q: str | None = None, since: RFC3339DateTime | None = None, until: RFC3339DateTime | None = None, after: str | None = None, limit: int | None = 100, request_options: RequestOptionsOrDict | None = None) -> ApiResult[PersonAppPage, GetApiPeopleV1ByIdAppsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns a paginated list of the applications a person has an account on, identified by their
SaaS Manager ID or email address. If an email address matches more than one person a 409
Conflict is returned.

**Required scope:** `People.Read` (Read-only access to people and teams)

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.people.with_raw_response.get_api_people_v1_by_id_apps("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type PersonAppPage
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetApiPeopleV1ByIdAppsErrorBody
```

**Async**

```python
result = await async_client.people.with_raw_response.get_api_people_v1_by_id_apps("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type PersonAppPage
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetApiPeopleV1ByIdAppsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>str</code> | The person's SaaS Manager ID (UUID) or an email address. |
| <code>filter_</code> | <code>str \| None</code> | A SCIM-style filter expression restricting the items returned. See the Filtering section of the introduction for the operators and syntax; the filterable fields are listed per resource.<br><br>**Filterable fields**<br><br>- **string:** `appUser.email`, `appUser.id`, `appUser.name`, `appUser.status`, `app[status]`, `id`, `name`, `status`<br>- **date:** `appUser.lastLoginDtm`, `appUser.lastModifiedDtm`<br>- **boolean:** `appUser.deleted`<br><br><br>**Filter examples**<br><br>- `name sw "Sales"` — Applications whose name starts with "Sales"<br>- `appUser.status eq "Active"` — Applications where the person's account is active<br>- `appUser.lastLoginDtm ge "2024-01-01"` — Applications the person logged in to on or after 1 Jan 2024<br>**Default**: <code>None</code> |
| <code>q</code> | <code>str \| None</code> | Free-text search across the resource's displayable fields.<br>**Default**: <code>None</code> |
| <code>since</code> | <code>RFC3339DateTime \| None</code> | Only return items modified at or after this ISO-8601 timestamp.<br>**Default**: <code>None</code> |
| <code>until</code> | <code>RFC3339DateTime \| None</code> | Only return items modified at or before this ISO-8601 timestamp.<br>**Default**: <code>None</code> |
| <code>after</code> | <code>str \| None</code> | Opaque pagination cursor supplied by SaaS Manager via the `link` response header and the `next` field.<br>**Default**: <code>None</code> |
| <code>limit</code> | <code>int \| None</code> | Maximum number of items to return per page (default 100, maximum 1000).<br>**Default**: <code>100</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](password1/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](password1/core/results.py)&#91;[PersonAppPage](password1/models/person_app_page.py), [GetApiPeopleV1ByIdAppsErrorBody](password1/errors/get_api_people_v1_by_id_apps_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[PersonAppPage](password1/models/person_app_page.py)</code> -- OK

**On `Failure`**: `error` is <code>[GetApiPeopleV1ByIdAppsErrorBody](password1/errors/get_api_people_v1_by_id_apps_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404, 409 | <code>[ErrorSaaSManagerApplicationsApi](password1/models/error_saa_s_manager_applications_api.py)</code> |
| 401, 403 | <code>[RawError](password1/core/results.py)</code> |
| anything unmapped | <code>[RawError](password1/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def patch_api_people_v1_by_id(id_: str, *, body: PersonPatch | PersonPatchDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[Person, PatchApiPeopleV1ByIdErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Partially updates a person: only the fields present in the request body are changed.
Omitting a field leaves it untouched, whereas sending an explicit `null` clears it.
At least one field must be supplied.

**Required scope:** `People.Write` (Write access to people and teams)

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.people.with_raw_response.patch_api_people_v1_by_id(
    "some example string",
    body=PersonPatch(
        job_title="Senior Customer Success Manager",
        cost_center="Customer Success",
        line_manager_email="jane.smith@example.com",
    ),
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type Person
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PatchApiPeopleV1ByIdErrorBody
```

**Async**

```python
result = await async_client.people.with_raw_response.patch_api_people_v1_by_id(
    "some example string",
    body=PersonPatch(
        job_title="Senior Customer Success Manager",
        cost_center="Customer Success",
        line_manager_email="jane.smith@example.com",
    ),
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type Person
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PatchApiPeopleV1ByIdErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>str</code> | The person's SaaS Manager ID (UUID) or an email address. |
| <code>body</code> | <code>[PersonPatch](password1/models/person_patch.py) \| [PersonPatchDict](password1/models/person_patch.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](password1/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](password1/core/results.py)&#91;[Person](password1/models/person.py), [PatchApiPeopleV1ByIdErrorBody](password1/errors/patch_api_people_v1_by_id_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[Person](password1/models/person.py)</code> -- OK

**On `Failure`**: `error` is <code>[PatchApiPeopleV1ByIdErrorBody](password1/errors/patch_api_people_v1_by_id_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404, 409 | <code>[ErrorSaaSManagerApplicationsApi](password1/models/error_saa_s_manager_applications_api.py)</code> |
| 401, 403 | <code>[RawError](password1/core/results.py)</code> |
| anything unmapped | <code>[RawError](password1/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def put_api_people_v1_by_id(id_: str, *, body: PersonPut | PersonPutDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[Person, PutApiPeopleV1ByIdErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a new person, or fully replaces an existing one when an ID is supplied (in the
route or in the body). When creating, the email address must not already be in use.
Set the line manager with lineManagerId or lineManagerEmail. Team membership is replaced
wholesale: supply either teams (by ID or name) or teamIds (not both) — omitting both
removes the person's manually-assigned teams.

**Required scope:** `People.Write` (Write access to people and teams)

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.people.with_raw_response.put_api_people_v1_by_id("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type Person
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PutApiPeopleV1ByIdErrorBody
```

**Async**

```python
result = await async_client.people.with_raw_response.put_api_people_v1_by_id("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type Person
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PutApiPeopleV1ByIdErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>str</code> | Optional SaaS Manager person ID (UUID) to replace. If omitted a new person is created. |
| <code>body</code> | <code>[PersonPut](password1/models/person_put.py) \| [PersonPutDict](password1/models/person_put.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](password1/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](password1/core/results.py)&#91;[Person](password1/models/person.py), [PutApiPeopleV1ByIdErrorBody](password1/errors/put_api_people_v1_by_id_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[Person](password1/models/person.py)</code> -- OK

**On `Failure`**: `error` is <code>[PutApiPeopleV1ByIdErrorBody](password1/errors/put_api_people_v1_by_id_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404, 409 | <code>[ErrorSaaSManagerApplicationsApi](password1/models/error_saa_s_manager_applications_api.py)</code> |
| 401, 403 | <code>[RawError](password1/core/results.py)</code> |
| anything unmapped | <code>[RawError](password1/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Scim

> Source: [Scim](password1/apis/scim.py)

<details>
<summary><code>def delete_api_scim_v2_users_by_user_id(user_id: UUID, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DeleteApiScimV2UsersByUserIdErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Removes a user's SaaS Manager access, following the SCIM 2.0 protocol (RFC 7644). Returns
204 No Content on success. System-managed and EPM-managed users cannot be deleted (400).

**Required scope:** `Users.Write` (Write access to users with access to SaaS Manager)

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.scim.with_raw_response.delete_api_scim_v2_users_by_user_id(UUID("00000000-0000-0000-0000-000000000000"))
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteApiScimV2UsersByUserIdErrorBody
```

**Async**

```python
result = await async_client.scim.with_raw_response.delete_api_scim_v2_users_by_user_id(
    UUID("00000000-0000-0000-0000-000000000000")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteApiScimV2UsersByUserIdErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>user_id</code> | <code>UUID</code> | The user's SCIM resource ID. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](password1/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](password1/core/results.py)&#91;None, [DeleteApiScimV2UsersByUserIdErrorBody](password1/errors/delete_api_scim_v2_users_by_user_id_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DeleteApiScimV2UsersByUserIdErrorBody](password1/errors/delete_api_scim_v2_users_by_user_id_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404 | <code>[ErrorSaaSManagerApplicationsApi](password1/models/error_saa_s_manager_applications_api.py)</code> |
| 401, 403 | <code>[RawError](password1/core/results.py)</code> |
| anything unmapped | <code>[RawError](password1/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_api_scim_v2_resource_types(*, filter_: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ScimResourceTypeScimListResponse, RawError]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns the SCIM 2.0 resource types this provider exposes (RFC 7643), in a SCIM `ListResponse`
envelope. SCIM clients read this during discovery. Per the SCIM standard, supplying a `filter`
is not permitted.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.scim.with_raw_response.get_api_scim_v2_resource_types()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ScimResourceTypeScimListResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

**Async**

```python
result = await async_client.scim.with_raw_response.get_api_scim_v2_resource_types()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ScimResourceTypeScimListResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>filter_</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](password1/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](password1/core/results.py)&#91;[ScimResourceTypeScimListResponse](password1/models/scim_resource_type_scim_list_response.py), [RawError](password1/core/results.py)&#93;</code>

**On `Success`**: `payload` is <code>[ScimResourceTypeScimListResponse](password1/models/scim_resource_type_scim_list_response.py)</code> -- OK

**On `Failure`**: `error` is <code>[RawError](password1/core/results.py)</code>

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_api_scim_v2_resource_types_user(*, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ScimResourceType, RawError]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns the SCIM 2.0 "User" resource type definition (RFC 7643).

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.scim.with_raw_response.get_api_scim_v2_resource_types_user()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ScimResourceType
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

**Async**

```python
result = await async_client.scim.with_raw_response.get_api_scim_v2_resource_types_user()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ScimResourceType
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>request_options</code> | <code>[RequestOptionsOrDict](password1/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](password1/core/results.py)&#91;[ScimResourceType](password1/models/scim_resource_type.py), [RawError](password1/core/results.py)&#93;</code>

**On `Success`**: `payload` is <code>[ScimResourceType](password1/models/scim_resource_type.py)</code> -- OK

**On `Failure`**: `error` is <code>[RawError](password1/core/results.py)</code>

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_api_scim_v2_users(*, start_index: int | None = 0, count: int | None = None, filter_: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ScimUserScimListResponse, GetApiScimV2UsersErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists users with SaaS Manager access, following the SCIM 2.0 protocol (RFC 7644). Results
are returned in a SCIM `ListResponse` envelope (`totalResults`, `itemsPerPage`,
`startIndex`, `Resources`).

Paging is SCIM-style — 1-based `startIndex` plus `count` (default and maximum 100) — not
the cursor paging used elsewhere in the SaaS Manager API. An optional SCIM `filter`
expression (e.g. `userName eq "john.doe@example.com"`) narrows the results.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.scim.with_raw_response.get_api_scim_v2_users()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ScimUserScimListResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetApiScimV2UsersErrorBody
```

**Async**

```python
result = await async_client.scim.with_raw_response.get_api_scim_v2_users()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ScimUserScimListResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetApiScimV2UsersErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>start_index</code> | <code>int \| None</code> | The 1-based index of the first result to return.<br>**Default**: <code>0</code> |
| <code>count</code> | <code>int \| None</code> | The maximum number of results per page (default and maximum 100).<br>**Default**: <code>None</code> |
| <code>filter_</code> | <code>str \| None</code> | An optional SCIM filter expression ([RFC 7644 §3.4.2.2](https://tools.ietf.org/html/rfc7644#section-3.4.2.2)).<br>Examples: `userName eq "john.doe@example.com"` (a specific user); `active eq true`<br>(enabled users); `userName sw "john"` (user names starting with "john");<br>`name.familyName eq "Smith"`.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](password1/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](password1/core/results.py)&#91;[ScimUserScimListResponse](password1/models/scim_user_scim_list_response.py), [GetApiScimV2UsersErrorBody](password1/errors/get_api_scim_v2_users_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ScimUserScimListResponse](password1/models/scim_user_scim_list_response.py)</code> -- OK

**On `Failure`**: `error` is <code>[GetApiScimV2UsersErrorBody](password1/errors/get_api_scim_v2_users_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ErrorSaaSManagerApplicationsApi](password1/models/error_saa_s_manager_applications_api.py)</code> |
| anything unmapped | <code>[RawError](password1/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_api_scim_v2_users_by_user_id(user_id: UUID, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ScimUser, GetApiScimV2UsersByUserIdErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Fetches a single user by SCIM resource ID, following the SCIM 2.0 protocol (RFC 7644).

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.scim.with_raw_response.get_api_scim_v2_users_by_user_id(UUID("00000000-0000-0000-0000-000000000000"))
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ScimUser
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetApiScimV2UsersByUserIdErrorBody
```

**Async**

```python
result = await async_client.scim.with_raw_response.get_api_scim_v2_users_by_user_id(
    UUID("00000000-0000-0000-0000-000000000000")
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ScimUser
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetApiScimV2UsersByUserIdErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>user_id</code> | <code>UUID</code> | The user's SCIM resource ID. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](password1/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](password1/core/results.py)&#91;[ScimUser](password1/models/scim_user.py), [GetApiScimV2UsersByUserIdErrorBody](password1/errors/get_api_scim_v2_users_by_user_id_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ScimUser](password1/models/scim_user.py)</code> -- OK

**On `Failure`**: `error` is <code>[GetApiScimV2UsersByUserIdErrorBody](password1/errors/get_api_scim_v2_users_by_user_id_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 404 | <code>[ErrorSaaSManagerApplicationsApi](password1/models/error_saa_s_manager_applications_api.py)</code> |
| anything unmapped | <code>[RawError](password1/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def patch_api_scim_v2_users_by_user_id(user_id: UUID, body: ScimPatch | ScimPatchDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ScimUser, PatchApiScimV2UsersByUserIdErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Applies a SCIM PATCH operation set to a user, following the SCIM 2.0 protocol (RFC 7644).
The request body must use the SCIM PatchOp schema
(`urn:ietf:params:scim:api:messages:2.0:PatchOp`) and supply one or more `add`/`replace`/
`remove` operations, each with a `path`. `userName` is immutable. EPM-managed and
system-managed users cannot be modified (403).

**Required scope:** `Users.Write` (Write access to users with access to SaaS Manager)

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.scim.with_raw_response.patch_api_scim_v2_users_by_user_id(
    UUID("00000000-0000-0000-0000-000000000000"),
    ScimPatch(
        schemas=["urn:ietf:params:scim:api:messages:2.0:PatchOp"],
        operations=[
            ScimPatchOp(op=OpSaaSManagerScimApi.REPLACE, path="title", value="Senior Customer Success Manager"),
            ScimPatchOp(op=OpSaaSManagerScimApi.REPLACE, path="name.givenName", value="Jonathan"),
            ScimPatchOp(op=OpSaaSManagerScimApi.REPLACE, path="active", value=False),
        ],
    ),
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ScimUser
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PatchApiScimV2UsersByUserIdErrorBody
```

**Async**

```python
result = await async_client.scim.with_raw_response.patch_api_scim_v2_users_by_user_id(
    UUID("00000000-0000-0000-0000-000000000000"),
    ScimPatch(
        schemas=["urn:ietf:params:scim:api:messages:2.0:PatchOp"],
        operations=[
            ScimPatchOp(op=OpSaaSManagerScimApi.REPLACE, path="title", value="Senior Customer Success Manager"),
            ScimPatchOp(op=OpSaaSManagerScimApi.REPLACE, path="name.givenName", value="Jonathan"),
            ScimPatchOp(op=OpSaaSManagerScimApi.REPLACE, path="active", value=False),
        ],
    ),
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ScimUser
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PatchApiScimV2UsersByUserIdErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>user_id</code> | <code>UUID</code> | The user's SCIM resource ID. |
| <code>body</code> | <code>[ScimPatch](password1/models/scim_patch.py) \| [ScimPatchDict](password1/models/scim_patch.py)</code> | The request body. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](password1/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](password1/core/results.py)&#91;[ScimUser](password1/models/scim_user.py), [PatchApiScimV2UsersByUserIdErrorBody](password1/errors/patch_api_scim_v2_users_by_user_id_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ScimUser](password1/models/scim_user.py)</code> -- OK

**On `Failure`**: `error` is <code>[PatchApiScimV2UsersByUserIdErrorBody](password1/errors/patch_api_scim_v2_users_by_user_id_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404 | <code>[ErrorSaaSManagerApplicationsApi](password1/models/error_saa_s_manager_applications_api.py)</code> |
| 401, 403 | <code>[RawError](password1/core/results.py)</code> |
| anything unmapped | <code>[RawError](password1/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def post_api_scim_v2_users(body: ScimUser | ScimUserDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ScimUser, PostApiScimV2UsersErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a user, following the SCIM 2.0 protocol (RFC 7644). `userName` is required and must
belong to a domain verified for your organization; it must not already be in use (a
duplicate returns 409). Server-controlled fields (`id`, `meta`) are ignored on the request
and set by the service. Returns 201 with the created user and a `Location` header.

**Required scope:** `Users.Write` (Write access to users with access to SaaS Manager)

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.scim.with_raw_response.post_api_scim_v2_users(ScimUser())
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ScimUser
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PostApiScimV2UsersErrorBody
```

**Async**

```python
result = await async_client.scim.with_raw_response.post_api_scim_v2_users(ScimUser())
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ScimUser
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PostApiScimV2UsersErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ScimUser](password1/models/scim_user.py) \| [ScimUserDict](password1/models/scim_user.py)</code> | The request body. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](password1/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](password1/core/results.py)&#91;[ScimUser](password1/models/scim_user.py), [PostApiScimV2UsersErrorBody](password1/errors/post_api_scim_v2_users_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ScimUser](password1/models/scim_user.py)</code> -- Created

**On `Failure`**: `error` is <code>[PostApiScimV2UsersErrorBody](password1/errors/post_api_scim_v2_users_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 409 | <code>[ErrorSaaSManagerApplicationsApi](password1/models/error_saa_s_manager_applications_api.py)</code> |
| 401, 403 | <code>[RawError](password1/core/results.py)</code> |
| anything unmapped | <code>[RawError](password1/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def put_api_scim_v2_users_by_user_id(user_id: UUID, body: ScimUser | ScimUserDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ScimUser, PutApiScimV2UsersByUserIdErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Replaces a user's attributes, following the SCIM 2.0 protocol (RFC 7644). Server-controlled
fields (`id`, `meta`) are ignored on the request. EPM-managed and system-managed users, and
users shared across multiple organizations, cannot be modified (403).

**Required scope:** `Users.Write` (Write access to users with access to SaaS Manager)

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.scim.with_raw_response.put_api_scim_v2_users_by_user_id(
    UUID("00000000-0000-0000-0000-000000000000"), ScimUser()
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ScimUser
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PutApiScimV2UsersByUserIdErrorBody
```

**Async**

```python
result = await async_client.scim.with_raw_response.put_api_scim_v2_users_by_user_id(
    UUID("00000000-0000-0000-0000-000000000000"), ScimUser()
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ScimUser
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PutApiScimV2UsersByUserIdErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>user_id</code> | <code>UUID</code> | The user's SCIM resource ID. |
| <code>body</code> | <code>[ScimUser](password1/models/scim_user.py) \| [ScimUserDict](password1/models/scim_user.py)</code> | The request body. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](password1/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](password1/core/results.py)&#91;[ScimUser](password1/models/scim_user.py), [PutApiScimV2UsersByUserIdErrorBody](password1/errors/put_api_scim_v2_users_by_user_id_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ScimUser](password1/models/scim_user.py)</code> -- OK

**On `Failure`**: `error` is <code>[PutApiScimV2UsersByUserIdErrorBody](password1/errors/put_api_scim_v2_users_by_user_id_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404, 409 | <code>[ErrorSaaSManagerApplicationsApi](password1/models/error_saa_s_manager_applications_api.py)</code> |
| 401, 403 | <code>[RawError](password1/core/results.py)</code> |
| anything unmapped | <code>[RawError](password1/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## SignInAttempts

> Source: [SignInAttempts](password1/apis/sign_in_attempts.py)

<details>
<summary><code>def list_sign_in_attempts_v2(body: EventRequest | EventRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[SignInAttemptResponse, ListSignInAttemptsV2ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns information about sign-in attempts to 1Password accounts. Each record includes the name and IP address of the user who attempted to sign in, when the attempt was made, the type of sign-in, the country, and for failed attempts the cause of failure. The request must include either a cursor from a previous response or a ResetCursor object with a start time.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.sign_in_attempts.with_raw_response.list_sign_in_attempts_v2(EventRequest())
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type SignInAttemptResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListSignInAttemptsV2ErrorBody
```

**Async**

```python
result = await async_client.sign_in_attempts.with_raw_response.list_sign_in_attempts_v2(EventRequest())
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type SignInAttemptResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListSignInAttemptsV2ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[EventRequest](password1/models/event_request.py) \| [EventRequestDict](password1/models/event_request.py)</code> | The request body. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](password1/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](password1/core/results.py)&#91;[SignInAttemptResponse](password1/models/sign_in_attempt_response.py), [ListSignInAttemptsV2ErrorBody](password1/errors/list_sign_in_attempts_v2_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[SignInAttemptResponse](password1/models/sign_in_attempt_response.py)</code> -- Successfully retrieved sign-in attempts

**On `Failure`**: `error` is <code>[ListSignInAttemptsV2ErrorBody](password1/errors/list_sign_in_attempts_v2_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 401, 429 | <code>[Error1PasswordEventsAuditEventsApi](password1/models/error1_password_events_audit_events_api.py)</code> |
| anything unmapped | <code>[RawError](password1/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Teams

> Source: [Teams](password1/apis/teams.py)

<details>
<summary><code>def delete_api_people_v1_teams_by_id(id_: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DeleteApiPeopleV1TeamsByIdErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes the team with the given ID, along with its descendants, and removes the
corresponding memberships from people. Teams that are in use by integrations cannot be
deleted.

**Required scope:** `People.Write` (Write access to people and teams)

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.teams.with_raw_response.delete_api_people_v1_teams_by_id("some example string")
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteApiPeopleV1TeamsByIdErrorBody
```

**Async**

```python
result = await async_client.teams.with_raw_response.delete_api_people_v1_teams_by_id("some example string")
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteApiPeopleV1TeamsByIdErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>str</code> | The team's ID. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](password1/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](password1/core/results.py)&#91;None, [DeleteApiPeopleV1TeamsByIdErrorBody](password1/errors/delete_api_people_v1_teams_by_id_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DeleteApiPeopleV1TeamsByIdErrorBody](password1/errors/delete_api_people_v1_teams_by_id_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404 | <code>[ErrorSaaSManagerApplicationsApi](password1/models/error_saa_s_manager_applications_api.py)</code> |
| 401, 403 | <code>[RawError](password1/core/results.py)</code> |
| anything unmapped | <code>[RawError](password1/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_api_people_v1_teams_by_id(id_: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[TeamListItem, GetApiPeopleV1TeamsByIdErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Fetches a single team by ID, including its parent team ID (if any).

**Required scope:** `People.Read` (Read-only access to people and teams)

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.teams.with_raw_response.get_api_people_v1_teams_by_id("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type TeamListItem
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetApiPeopleV1TeamsByIdErrorBody
```

**Async**

```python
result = await async_client.teams.with_raw_response.get_api_people_v1_teams_by_id("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type TeamListItem
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetApiPeopleV1TeamsByIdErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>str</code> | The team's ID. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](password1/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](password1/core/results.py)&#91;[TeamListItem](password1/models/team_list_item.py), [GetApiPeopleV1TeamsByIdErrorBody](password1/errors/get_api_people_v1_teams_by_id_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[TeamListItem](password1/models/team_list_item.py)</code> -- OK

**On `Failure`**: `error` is <code>[GetApiPeopleV1TeamsByIdErrorBody](password1/errors/get_api_people_v1_teams_by_id_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404 | <code>[ErrorSaaSManagerApplicationsApi](password1/models/error_saa_s_manager_applications_api.py)</code> |
| 401, 403 | <code>[RawError](password1/core/results.py)</code> |
| anything unmapped | <code>[RawError](password1/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_api_people_v1_teams_list(*, request_options: RequestOptionsOrDict | None = None) -> ApiResult[list[TeamListItem], GetApiPeopleV1TeamsListErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns all teams as a flat list; each entry carries its parent team ID (if any).

**Required scope:** `People.Read` (Read-only access to people and teams)

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.teams.with_raw_response.get_api_people_v1_teams_list()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type list[TeamListItem]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetApiPeopleV1TeamsListErrorBody
```

**Async**

```python
result = await async_client.teams.with_raw_response.get_api_people_v1_teams_list()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type list[TeamListItem]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetApiPeopleV1TeamsListErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>request_options</code> | <code>[RequestOptionsOrDict](password1/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](password1/core/results.py)&#91;list&#91;[TeamListItem](password1/models/team_list_item.py)&#93;, [GetApiPeopleV1TeamsListErrorBody](password1/errors/get_api_people_v1_teams_list_error.py)&#93;</code>

**On `Success`**: `payload` is <code>list&#91;[TeamListItem](password1/models/team_list_item.py)&#93;</code> -- OK

**On `Failure`**: `error` is <code>[GetApiPeopleV1TeamsListErrorBody](password1/errors/get_api_people_v1_teams_list_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 401, 403 | <code>[RawError](password1/core/results.py)</code> |
| anything unmapped | <code>[RawError](password1/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_api_people_v1_teams_tree(*, request_options: RequestOptionsOrDict | None = None) -> ApiResult[list[TeamTree], GetApiPeopleV1TeamsTreeErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns all teams as a nested tree, starting from the root teams.

**Required scope:** `People.Read` (Read-only access to people and teams)

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.teams.with_raw_response.get_api_people_v1_teams_tree()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type list[TeamTree]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetApiPeopleV1TeamsTreeErrorBody
```

**Async**

```python
result = await async_client.teams.with_raw_response.get_api_people_v1_teams_tree()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type list[TeamTree]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetApiPeopleV1TeamsTreeErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>request_options</code> | <code>[RequestOptionsOrDict](password1/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](password1/core/results.py)&#91;list&#91;[TeamTree](password1/models/team_tree.py)&#93;, [GetApiPeopleV1TeamsTreeErrorBody](password1/errors/get_api_people_v1_teams_tree_error.py)&#93;</code>

**On `Success`**: `payload` is <code>list&#91;[TeamTree](password1/models/team_tree.py)&#93;</code> -- OK

**On `Failure`**: `error` is <code>[GetApiPeopleV1TeamsTreeErrorBody](password1/errors/get_api_people_v1_teams_tree_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 401, 403 | <code>[RawError](password1/core/results.py)</code> |
| anything unmapped | <code>[RawError](password1/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def put_api_people_v1_teams(*, body: TeamListItem | TeamListItemDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[TeamListItem, PutApiPeopleV1TeamsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a new team when no ID is supplied (returns 201 with the created team), or updates
an existing team's name and/or parent when an ID is supplied (returns 200). A team cannot
be moved beneath one of its own descendants.

**Required scope:** `People.Write` (Write access to people and teams)

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.teams.with_raw_response.put_api_people_v1_teams(
    body=TeamListItem(parent_id="65207c3ffa0d2abb07955315", id="65207c3ffa0d2abb07955316", name="Customer Success")
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type TeamListItem
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PutApiPeopleV1TeamsErrorBody
```

**Async**

```python
result = await async_client.teams.with_raw_response.put_api_people_v1_teams(
    body=TeamListItem(parent_id="65207c3ffa0d2abb07955315", id="65207c3ffa0d2abb07955316", name="Customer Success")
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type TeamListItem
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PutApiPeopleV1TeamsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[TeamListItem](password1/models/team_list_item.py) \| [TeamListItemDict](password1/models/team_list_item.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](password1/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](password1/core/results.py)&#91;[TeamListItem](password1/models/team_list_item.py), [PutApiPeopleV1TeamsErrorBody](password1/errors/put_api_people_v1_teams_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[TeamListItem](password1/models/team_list_item.py)</code> -- Created

**On `Failure`**: `error` is <code>[PutApiPeopleV1TeamsErrorBody](password1/errors/put_api_people_v1_teams_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404 | <code>[ErrorSaaSManagerApplicationsApi](password1/models/error_saa_s_manager_applications_api.py)</code> |
| 401, 403 | <code>[RawError](password1/core/results.py)</code> |
| anything unmapped | <code>[RawError](password1/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Vaults

> Source: [Vaults](password1/apis/vaults.py)

<details>
<summary><code>def get_vault_by_id1(vault_uuid: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[Vault1PasswordConnectServerVaultsApi, GetVaultById1ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Send a `GET` request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.vaults.with_raw_response.get_vault_by_id1("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type Vault1PasswordConnectServerVaultsApi
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetVaultById1ErrorBody
```

**Async**

```python
result = await async_client.vaults.with_raw_response.get_vault_by_id1("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type Vault1PasswordConnectServerVaultsApi
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetVaultById1ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>vault_uuid</code> | <code>str</code> | The UUID of the Vault to fetch Items from |
| <code>request_options</code> | <code>[RequestOptionsOrDict](password1/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](password1/core/results.py)&#91;[Vault1PasswordConnectServerVaultsApi](password1/models/vault1_password_connect_server_vaults_api.py), [GetVaultById1ErrorBody](password1/errors/get_vault_by_id1_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[Vault1PasswordConnectServerVaultsApi](password1/models/vault1_password_connect_server_vaults_api.py)</code> -- OK

**On `Failure`**: `error` is <code>[GetVaultById1ErrorBody](password1/errors/get_vault_by_id1_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 401, 403, 404 | <code>[ErrorResponse](password1/models/error_response.py)</code> |
| anything unmapped | <code>[RawError](password1/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_vaults(*, filter_: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[list[Vault1PasswordConnectServerVaultsApi], GetVaultsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Send a `GET` request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.vaults.with_raw_response.get_vaults(filter_="name eq \"Some Vault Name\"")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type list[Vault1PasswordConnectServerVaultsApi]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetVaultsErrorBody
```

**Async**

```python
result = await async_client.vaults.with_raw_response.get_vaults(filter_="name eq \"Some Vault Name\"")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type list[Vault1PasswordConnectServerVaultsApi]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetVaultsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>filter_</code> | <code>str \| None</code> | Filter the Vault collection based on Vault name using SCIM eq filter<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](password1/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](password1/core/results.py)&#91;list&#91;[Vault1PasswordConnectServerVaultsApi](password1/models/vault1_password_connect_server_vaults_api.py)&#93;, [GetVaultsErrorBody](password1/errors/get_vaults_error.py)&#93;</code>

**On `Success`**: `payload` is <code>list&#91;[Vault1PasswordConnectServerVaultsApi](password1/models/vault1_password_connect_server_vaults_api.py)&#93;</code> -- OK

**On `Failure`**: `error` is <code>[GetVaultsErrorBody](password1/errors/get_vaults_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 401 | <code>[ErrorResponse](password1/models/error_response.py)</code> |
| anything unmapped | <code>[RawError](password1/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_vault_by_id(vault_uuid: UUID, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[Vault1PasswordConnectServerVaultsApi, GetVaultByIdErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns detailed information about a specific vault identified by its UUID, including its name, description, attribute version, content version, and item count.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.vaults.with_raw_response.get_vault_by_id(UUID("00000000-0000-0000-0000-000000000000"))
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type Vault1PasswordConnectServerVaultsApi
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetVaultByIdErrorBody
```

**Async**

```python
result = await async_client.vaults.with_raw_response.get_vault_by_id(UUID("00000000-0000-0000-0000-000000000000"))
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type Vault1PasswordConnectServerVaultsApi
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetVaultByIdErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>vault_uuid</code> | <code>UUID</code> | The UUID of the vault. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](password1/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](password1/core/results.py)&#91;[Vault1PasswordConnectServerVaultsApi](password1/models/vault1_password_connect_server_vaults_api.py), [GetVaultByIdErrorBody](password1/errors/get_vault_by_id_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[Vault1PasswordConnectServerVaultsApi](password1/models/vault1_password_connect_server_vaults_api.py)</code> -- Successfully retrieved vault details

**On `Failure`**: `error` is <code>[GetVaultByIdErrorBody](password1/errors/get_vault_by_id_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 401, 404 | <code>[Error1PasswordConnectActivityApi](password1/models/error1_password_connect_activity_api.py)</code> |
| anything unmapped | <code>[RawError](password1/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_vaults(*, filter_: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[list[Vault1PasswordConnectServerVaultsApi], ListVaultsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns a list of all vaults the Connect server has been authorized to access. Each vault includes its unique identifier, name, description, and attribute version.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.vaults.with_raw_response.list_vaults()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type list[Vault1PasswordConnectServerVaultsApi]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListVaultsErrorBody
```

**Async**

```python
result = await async_client.vaults.with_raw_response.list_vaults()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type list[Vault1PasswordConnectServerVaultsApi]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListVaultsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>filter_</code> | <code>str \| None</code> | A SCIM-style filter to narrow results. For example, use title eq "Example" to filter items by title.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](password1/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](password1/core/results.py)&#91;list&#91;[Vault1PasswordConnectServerVaultsApi](password1/models/vault1_password_connect_server_vaults_api.py)&#93;, [ListVaultsErrorBody](password1/errors/list_vaults_error.py)&#93;</code>

**On `Success`**: `payload` is <code>list&#91;[Vault1PasswordConnectServerVaultsApi](password1/models/vault1_password_connect_server_vaults_api.py)&#93;</code> -- Successfully retrieved vaults

**On `Failure`**: `error` is <code>[ListVaultsErrorBody](password1/errors/list_vaults_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 401 | <code>[Error1PasswordConnectActivityApi](password1/models/error1_password_connect_activity_api.py)</code> |
| anything unmapped | <code>[RawError](password1/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Workflows

> Source: [Workflows](password1/apis/workflows.py)

<details>
<summary><code>def get_api_workflows_v1(*, filter_: str | None = None, q: str | None = None, since: RFC3339DateTime | None = None, until: RFC3339DateTime | None = None, after: str | None = None, limit: int | None = 100, request_options: RequestOptionsOrDict | None = None) -> ApiResult[WorkflowPage, GetApiWorkflowsV1ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns a paginated list of the published workflows in your organization, including each
workflow's trigger and steps. Use `filter` and `q` to narrow the results, and
follow the `next` link (also provided in the `link` response header) to page
through large result sets.

**Required scope:** `Workflows.Read` (Read-only access to workflow definitions)

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.workflows.with_raw_response.get_api_workflows_v1()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type WorkflowPage
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetApiWorkflowsV1ErrorBody
```

**Async**

```python
result = await async_client.workflows.with_raw_response.get_api_workflows_v1()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type WorkflowPage
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetApiWorkflowsV1ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>filter_</code> | <code>str \| None</code> | A SCIM-style filter expression restricting the items returned. See the Filtering section of the introduction for the operators and syntax; the filterable fields are listed per resource.<br><br>**Filterable fields**<br><br>- **string:** `createdBy.email`, `createdBy.name`, `createdBy.userId`, `id`, `lastModifiedBy.email`, `lastModifiedBy.name`, `lastModifiedBy.userId`, `name`, `steps[customName]`, `steps[id]`, `steps[name]`, `steps[type]`, `trigger.dayOfWeek`, `trigger.id`, `trigger.name`, `trigger.period`, `trigger.type`<br>- **number:** `trigger.everyNPeriods`, `trigger.hour`<br>- **date:** `createdDtm`, `lastModifiedDtm`, `trigger.startDate`<br>- **boolean:** `deleted`, `enabled`<br><br><br>**Filter examples**<br><br>- `name eq "Onboarding workflow"` — The workflow named "Onboarding workflow"<br>- `name sw "Contr"` — Workflows whose name starts with "Contr", e.g. "Contractor offboarding"<br>- `trigger.type eq "PersonFilter"` — Workflows triggered by a person filter<br>- `enabled eq true` — Workflows that are enabled<br>- `lastModifiedDtm ge "2022-01-01"` — Workflows modified on or after 1 Jan 2022<br>- `deleted eq true` — Show deleted workflows (excluded by default)<br>**Default**: <code>None</code> |
| <code>q</code> | <code>str \| None</code> | Free-text search across the resource's displayable fields.<br>**Default**: <code>None</code> |
| <code>since</code> | <code>RFC3339DateTime \| None</code> | Only return items modified at or after this ISO-8601 timestamp.<br>**Default**: <code>None</code> |
| <code>until</code> | <code>RFC3339DateTime \| None</code> | Only return items modified at or before this ISO-8601 timestamp.<br>**Default**: <code>None</code> |
| <code>after</code> | <code>str \| None</code> | Opaque pagination cursor supplied by SaaS Manager via the `link` response header and the `next` field.<br>**Default**: <code>None</code> |
| <code>limit</code> | <code>int \| None</code> | Maximum number of items to return per page (default 100, maximum 1000).<br>**Default**: <code>100</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](password1/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](password1/core/results.py)&#91;[WorkflowPage](password1/models/workflow_page.py), [GetApiWorkflowsV1ErrorBody](password1/errors/get_api_workflows_v1_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[WorkflowPage](password1/models/workflow_page.py)</code> -- OK

**On `Failure`**: `error` is <code>[GetApiWorkflowsV1ErrorBody](password1/errors/get_api_workflows_v1_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ErrorSaaSManagerApplicationsApi](password1/models/error_saa_s_manager_applications_api.py)</code> |
| 401, 403 | <code>[RawError](password1/core/results.py)</code> |
| anything unmapped | <code>[RawError](password1/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_api_workflows_v1_by_workflow_id(workflow_id: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[WorkflowPage, GetApiWorkflowsV1ByWorkflowIdErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns the published workflow with the given ID, including its trigger and steps. The
workflow is returned inside a one-item result page (empty if no workflow has that ID).

**Required scope:** `Workflows.Read` (Read-only access to workflow definitions)

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.workflows.with_raw_response.get_api_workflows_v1_by_workflow_id("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type WorkflowPage
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetApiWorkflowsV1ByWorkflowIdErrorBody
```

**Async**

```python
result = await async_client.workflows.with_raw_response.get_api_workflows_v1_by_workflow_id("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type WorkflowPage
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetApiWorkflowsV1ByWorkflowIdErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>workflow_id</code> | <code>str</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](password1/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](password1/core/results.py)&#91;[WorkflowPage](password1/models/workflow_page.py), [GetApiWorkflowsV1ByWorkflowIdErrorBody](password1/errors/get_api_workflows_v1_by_workflow_id_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[WorkflowPage](password1/models/workflow_page.py)</code> -- OK

**On `Failure`**: `error` is <code>[GetApiWorkflowsV1ByWorkflowIdErrorBody](password1/errors/get_api_workflows_v1_by_workflow_id_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ErrorSaaSManagerApplicationsApi](password1/models/error_saa_s_manager_applications_api.py)</code> |
| 401, 403 | <code>[RawError](password1/core/results.py)</code> |
| anything unmapped | <code>[RawError](password1/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_api_workflows_v1_by_workflow_id_runs(workflow_id: str, *, filter_: str | None = None, q: str | None = None, since: RFC3339DateTime | None = None, until: RFC3339DateTime | None = None, after: str | None = None, limit: int | None = 100, variables: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[WorkflowRunPage, GetApiWorkflowsV1ByWorkflowIdRunsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns a paginated list of the runs (individual executions) of a workflow, including the
run's context, current step states and any waiting actions. Use `filter` and
`q` to narrow the results, and follow the `next` link to page through large
result sets.

**Variables:** workflow variable values are not returned by default. Pass the
`variables` query parameter — a comma-separated list of variable IDs — to include
those variables' values in each run's context. Reading the value of a **secret** (password)
variable additionally requires the `Workflows.Runs.ReadSecrets` scope; requesting a
secret variable without it returns `401`.

**Required scope:** `Workflows.Runs.Read` (Read-only access to workflow runs)

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.workflows.with_raw_response.get_api_workflows_v1_by_workflow_id_runs("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type WorkflowRunPage
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetApiWorkflowsV1ByWorkflowIdRunsErrorBody
```

**Async**

```python
result = await async_client.workflows.with_raw_response.get_api_workflows_v1_by_workflow_id_runs("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type WorkflowRunPage
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetApiWorkflowsV1ByWorkflowIdRunsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>workflow_id</code> | <code>str</code> | Value sent with the request. |
| <code>filter_</code> | <code>str \| None</code> | A SCIM-style filter expression restricting the items returned. See the Filtering section of the introduction for the operators and syntax; the filterable fields are listed per resource.<br><br>**Filterable fields**<br><br>- **string:** `context.app.id`, `context.app.name`, `context.appUser.appId`, `context.appUser.appInstanceName`, `context.appUser.appName`, `context.appUser.id`, `context.appUser.primaryExternalEmail`, `context.appUser.primaryExternalId`, `context.appUser.userEmail`, `context.appUser.userId`, `context.appUser.userName`, `context.person.email`, `context.person.id`, `context.person.lineManager.email`, `context.person.lineManager.id`, `context.person.lineManager.name`, `context.person.name`, `context.task.appliesToItemId`, `context.task.appliesToItemName`, `context.task.appliesToType`, `context.task.assignedTo.email`, `context.task.assignedTo.id`, `context.task.assignedTo.name`, `context.task.description`, `context.task.id`, `context.task.owner.email`, `context.task.owner.id`, `context.task.owner.name`, `context.task.status`, `context.task.taskTypeId`, `context.task.title`, `createdBy.email`, `createdBy.name`, `createdBy.userId`, `id`, `lastModifiedBy.email`, `lastModifiedBy.name`, `lastModifiedBy.userId`, `status`, `steps[failed.message]`, `steps[id]`, `steps[status]`<br>- **date:** `context.person.leavingDate`, `context.person.startDate`, `context.task.dueDate`, `createdDtm`, `lastModifiedDtm`, `steps[completed.dtm]`, `steps[failed.dtm]`, `steps[waiting.dtm]`, `steps[waiting.untilDtm]`, `waitingUntilDtm`<br>- **boolean:** `deleted`<br><br><br>**Filter examples**<br><br>- `status eq "Waiting"` — Runs that are currently waiting for input<br>- `steps[status eq "Waiting"]` — Runs with a step that is waiting<br>- `context.person.email eq "new.starter@example.com"` — Runs whose context person has the given email<br>- `createdDtm ge "2022-01-01"` — Runs created on or after 1 Jan 2022<br>- `not (waitingUntilDtm pr)` — Runs that are not waiting until a future time<br>**Default**: <code>None</code> |
| <code>q</code> | <code>str \| None</code> | Free-text search across the resource's displayable fields.<br>**Default**: <code>None</code> |
| <code>since</code> | <code>RFC3339DateTime \| None</code> | Only return items modified at or after this ISO-8601 timestamp.<br>**Default**: <code>None</code> |
| <code>until</code> | <code>RFC3339DateTime \| None</code> | Only return items modified at or before this ISO-8601 timestamp.<br>**Default**: <code>None</code> |
| <code>after</code> | <code>str \| None</code> | Opaque pagination cursor supplied by SaaS Manager via the `link` response header and the `next` field.<br>**Default**: <code>None</code> |
| <code>limit</code> | <code>int \| None</code> | Maximum number of items to return per page (default 100, maximum 1000).<br>**Default**: <code>100</code> |
| <code>variables</code> | <code>str \| None</code> | A comma-separated list of workflow variable IDs whose values should be included in each run's context. Values are omitted unless requested here. Reading a secret (password) variable additionally requires the `Workflows.Runs.ReadSecrets` scope.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](password1/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](password1/core/results.py)&#91;[WorkflowRunPage](password1/models/workflow_run_page.py), [GetApiWorkflowsV1ByWorkflowIdRunsErrorBody](password1/errors/get_api_workflows_v1_by_workflow_id_runs_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[WorkflowRunPage](password1/models/workflow_run_page.py)</code> -- OK

**On `Failure`**: `error` is <code>[GetApiWorkflowsV1ByWorkflowIdRunsErrorBody](password1/errors/get_api_workflows_v1_by_workflow_id_runs_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404 | <code>[ErrorSaaSManagerApplicationsApi](password1/models/error_saa_s_manager_applications_api.py)</code> |
| 401, 403 | <code>[RawError](password1/core/results.py)</code> |
| anything unmapped | <code>[RawError](password1/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_api_workflows_v1_by_workflow_id_runs_by_run_id(workflow_id: str, run_id: str, *, variables: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[WorkflowRunPage, GetApiWorkflowsV1ByWorkflowIdRunsByRunIdErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns the run with the given ID for the workflow, including its context and step states,
inside a one-item result page (empty if no run has that ID). The `variables` query
parameter and the `Workflows.Runs.ReadSecrets` scope behave as for listing runs.

**Required scope:** `Workflows.Runs.Read` (Read-only access to workflow runs)

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.workflows.with_raw_response.get_api_workflows_v1_by_workflow_id_runs_by_run_id(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type WorkflowRunPage
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetApiWorkflowsV1ByWorkflowIdRunsByRunIdErrorBody
```

**Async**

```python
result = await async_client.workflows.with_raw_response.get_api_workflows_v1_by_workflow_id_runs_by_run_id(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type WorkflowRunPage
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetApiWorkflowsV1ByWorkflowIdRunsByRunIdErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>workflow_id</code> | <code>str</code> | Value sent with the request. |
| <code>run_id</code> | <code>str</code> | Value sent with the request. |
| <code>variables</code> | <code>str \| None</code> | A comma-separated list of workflow variable IDs whose values should be included in each run's context. Values are omitted unless requested here. Reading a secret (password) variable additionally requires the `Workflows.Runs.ReadSecrets` scope.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](password1/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](password1/core/results.py)&#91;[WorkflowRunPage](password1/models/workflow_run_page.py), [GetApiWorkflowsV1ByWorkflowIdRunsByRunIdErrorBody](password1/errors/get_api_workflows_v1_by_workflow_id_runs_by_run_id_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[WorkflowRunPage](password1/models/workflow_run_page.py)</code> -- OK

**On `Failure`**: `error` is <code>[GetApiWorkflowsV1ByWorkflowIdRunsByRunIdErrorBody](password1/errors/get_api_workflows_v1_by_workflow_id_runs_by_run_id_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404 | <code>[ErrorSaaSManagerApplicationsApi](password1/models/error_saa_s_manager_applications_api.py)</code> |
| 401, 403 | <code>[RawError](password1/core/results.py)</code> |
| anything unmapped | <code>[RawError](password1/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def post_api_workflows_v1_by_workflow_id_runs_by_run_id_fired_signals_by_activity_id_by_signal_name(workflow_id: str, run_id: str, activity_id: str, signal_name: str, *, iteration_id: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, PostApiWorkflowsV1ByWorkflowIdRunsByRunIdFiredSignalsByActivityIdBySignalNameErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Fires a named signal (for example an approval or rejection) on a workflow step that is
currently waiting for input, allowing the run to continue. The valid signals for a waiting
step — and the URL to call to fire each one — are listed under the step's `waiting.actions`
in the run's response, so a client can simply `POST` to the supplied `href`.

Returns `200` when the signal was fired and the run advanced. Returns `409` if the
step is no longer waiting (for example it has already been signalled or has timed out), and
`404` if the run or workflow cannot be found.

**Required scope:** `Workflows.Runs.Execute` (Execute workflow run actions)

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.workflows.with_raw_response.post_api_workflows_v1_by_workflow_id_runs_by_run_id_fired_signals_by_activity_id_by_signal_name(
    "some example string", "some example string", "some example string", "some example string"
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        # TODO: Handle 'error' of type
        # PostApiWorkflowsV1ByWorkflowIdRunsByRunIdFiredSignalsByActivityIdBySignalNameErrorBody
        ...
```

**Async**

```python
result = await async_client.workflows.with_raw_response.post_api_workflows_v1_by_workflow_id_runs_by_run_id_fired_signals_by_activity_id_by_signal_name(
    "some example string", "some example string", "some example string", "some example string"
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        # TODO: Handle 'error' of type
        # PostApiWorkflowsV1ByWorkflowIdRunsByRunIdFiredSignalsByActivityIdBySignalNameErrorBody
        ...
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>workflow_id</code> | <code>str</code> | The workflow's ID. |
| <code>run_id</code> | <code>str</code> | The run's ID. |
| <code>activity_id</code> | <code>str</code> | The ID of the waiting step the signal is fired on. |
| <code>signal_name</code> | <code>str</code> | The name of the signal to fire (one of the step's waiting actions). |
| <code>iteration_id</code> | <code>str \| None</code> | Optional iteration ID, for a step inside a loop.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](password1/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](password1/core/results.py)&#91;None, [PostApiWorkflowsV1ByWorkflowIdRunsByRunIdFiredSignalsByActivityIdBySignalNameErrorBody](password1/errors/post_api_workflows_v1_by_workflow_id_runs_by_run_id_fired_signals_by_activity_id_by_signal_name_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[PostApiWorkflowsV1ByWorkflowIdRunsByRunIdFiredSignalsByActivityIdBySignalNameErrorBody](password1/errors/post_api_workflows_v1_by_workflow_id_runs_by_run_id_fired_signals_by_activity_id_by_signal_name_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404, 409 | <code>[ErrorSaaSManagerApplicationsApi](password1/models/error_saa_s_manager_applications_api.py)</code> |
| 401, 403 | <code>[RawError](password1/core/results.py)</code> |
| anything unmapped | <code>[RawError](password1/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

