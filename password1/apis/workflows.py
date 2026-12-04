from __future__ import annotations

from uuid import UUID, uuid4

from ..auth import AsyncAuthSchemes, AuthSchemes
from ..core import (
    AnySchemes,
    ApiResult,
    AsyncAnySchemes,
    AsyncRawClient,
    AsyncRequestOptionsOrDict,
    RawClient,
    RequestOptionsOrDict,
    RFC3339DateTime,
    SecuredRawResponse,
    async_empty_response,
    async_json_decoder,
    empty_response,
    for_scopes,
    json_decoder,
    param,
    unwrap,
)
from ..errors.get_api_workflows_v1_by_workflow_id_error import (
    GetApiWorkflowsV1ByWorkflowIdErrorBody,
    get_api_workflows_v1_by_workflow_id_error_mapper,
)
from ..errors.get_api_workflows_v1_by_workflow_id_runs_by_run_id_error import (
    GetApiWorkflowsV1ByWorkflowIdRunsByRunIdErrorBody,
    get_api_workflows_v1_by_workflow_id_runs_by_run_id_error_mapper,
)
from ..errors.get_api_workflows_v1_by_workflow_id_runs_error import (
    GetApiWorkflowsV1ByWorkflowIdRunsErrorBody,
    get_api_workflows_v1_by_workflow_id_runs_error_mapper,
)
from ..errors.get_api_workflows_v1_error import GetApiWorkflowsV1ErrorBody, get_api_workflows_v1_error_mapper
from ..errors.post_api_workflows_v1_by_workflow_id_runs_by_run_id_fired_signals_by_activity_id_by_signal_name_error import (
    PostApiWorkflowsV1ByWorkflowIdRunsByRunIdFiredSignalsByActivityIdBySignalNameErrorBody,
    post_api_workflows_v1_by_workflow_id_runs_by_run_id_fired_signals_by_activity_id_by_signal_name_error_mapper,
)
from ..models.workflow_page import WorkflowPage
from ..models.workflow_run_page import WorkflowRunPage
from ..server.server import Server


class Workflows:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = WorkflowsWithRawResponse(client, server, auth)

    def get_api_workflows_v1(
        self,
        *,
        filter_: str | None = None,
        q: str | None = None,
        since: RFC3339DateTime | None = None,
        until: RFC3339DateTime | None = None,
        after: str | None = None,
        limit: int | None = 100,
        request_options: RequestOptionsOrDict | None = None,
    ) -> WorkflowPage:
        """Returns a paginated list of the published workflows in your organization, including each workflow's trigger
        and steps. Use ``filter`` and ``q`` to narrow the results, and follow the ``next`` link (also provided in the
        ``link`` response header) to page through large result sets.

        **Required scope:** ``Workflows.Read`` (Read-only access to workflow definitions)

        Args:
            filter_: A SCIM-style filter expression restricting the items returned. See the Filtering section of the
                introduction for the operators and syntax; the filterable fields are listed per resource. **Filterable
                fields** - **string:** ``createdBy.email``, ``createdBy.name``, ``createdBy.userId``, ``id``,
                ``lastModifiedBy.email``, ``lastModifiedBy.name``, ``lastModifiedBy.userId``, ``name``,
                ``steps[customName]``, ``steps[id]``, ``steps[name]``, ``steps[type]``, ``trigger.dayOfWeek``,
                ``trigger.id``, ``trigger.name``, ``trigger.period``, ``trigger.type`` - **number:**
                ``trigger.everyNPeriods``, ``trigger.hour`` - **date:** ``createdDtm``, ``lastModifiedDtm``,
                ``trigger.startDate`` - **boolean:** ``deleted``, ``enabled`` **Filter examples** - ``name eq
                "Onboarding workflow"`` — The workflow named "Onboarding workflow" - ``name sw "Contr"`` — Workflows
                whose name starts with "Contr", e.g. "Contractor offboarding" - ``trigger.type eq "PersonFilter"`` —
                Workflows triggered by a person filter - ``enabled eq true`` — Workflows that are enabled -
                ``lastModifiedDtm ge "2022-01-01"`` — Workflows modified on or after 1 Jan 2022 - ``deleted eq true`` —
                Show deleted workflows (excluded by default)
            q: Free-text search across the resource's displayable fields.
            since: Only return items modified at or after this ISO-8601 timestamp.
            until: Only return items modified at or before this ISO-8601 timestamp.
            after: Opaque pagination cursor supplied by SaaS Manager via the ``link`` response header and the ``next``
                field.
            limit: Maximum number of items to return per page (default 100, maximum 1000).
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: Bad Request Unauthorized Forbidden ``error`` is ``ErrorSaaSManagerApplicationsApi | RawError``."""
        return unwrap(
            self._with_raw_response.get_api_workflows_v1(
                filter_=filter_,
                q=q,
                since=since,
                until=until,
                after=after,
                limit=limit,
                request_options=request_options,
            ),
        )

    def get_api_workflows_v1_by_workflow_id(
        self, workflow_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> WorkflowPage:
        """Returns the published workflow with the given ID, including its trigger and steps. The workflow is returned
        inside a one-item result page (empty if no workflow has that ID).

        **Required scope:** ``Workflows.Read`` (Read-only access to workflow definitions)

        Args:
            workflow_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: Bad Request Unauthorized Forbidden ``error`` is ``ErrorSaaSManagerApplicationsApi | RawError``."""
        return unwrap(
            self._with_raw_response.get_api_workflows_v1_by_workflow_id(workflow_id, request_options=request_options)
        )

    def get_api_workflows_v1_by_workflow_id_runs(
        self,
        workflow_id: str,
        *,
        filter_: str | None = None,
        q: str | None = None,
        since: RFC3339DateTime | None = None,
        until: RFC3339DateTime | None = None,
        after: str | None = None,
        limit: int | None = 100,
        variables: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> WorkflowRunPage:
        """Returns a paginated list of the runs (individual executions) of a workflow, including the run's context,
        current step states and any waiting actions. Use ``filter`` and ``q`` to narrow the results, and follow the
        ``next`` link to page through large result sets.

        **Variables:** workflow variable values are not returned by default. Pass the ``variables`` query parameter — a
        comma-separated list of variable IDs — to include those variables' values in each run's context. Reading the
        value of a **secret** (password) variable additionally requires the ``Workflows.Runs.ReadSecrets`` scope;
        requesting a secret variable without it returns ``401``.

        **Required scope:** ``Workflows.Runs.Read`` (Read-only access to workflow runs)

        Args:
            workflow_id: Value sent with the request.
            filter_: A SCIM-style filter expression restricting the items returned. See the Filtering section of the
                introduction for the operators and syntax; the filterable fields are listed per resource. **Filterable
                fields** - **string:** ``context.app.id``, ``context.app.name``, ``context.appUser.appId``,
                ``context.appUser.appInstanceName``, ``context.appUser.appName``, ``context.appUser.id``,
                ``context.appUser.primaryExternalEmail``, ``context.appUser.primaryExternalId``,
                ``context.appUser.userEmail``, ``context.appUser.userId``, ``context.appUser.userName``,
                ``context.person.email``, ``context.person.id``, ``context.person.lineManager.email``,
                ``context.person.lineManager.id``, ``context.person.lineManager.name``, ``context.person.name``,
                ``context.task.appliesToItemId``, ``context.task.appliesToItemName``, ``context.task.appliesToType``,
                ``context.task.assignedTo.email``, ``context.task.assignedTo.id``, ``context.task.assignedTo.name``,
                ``context.task.description``, ``context.task.id``, ``context.task.owner.email``,
                ``context.task.owner.id``, ``context.task.owner.name``, ``context.task.status``,
                ``context.task.taskTypeId``, ``context.task.title``, ``createdBy.email``, ``createdBy.name``,
                ``createdBy.userId``, ``id``, ``lastModifiedBy.email``, ``lastModifiedBy.name``,
                ``lastModifiedBy.userId``, ``status``, ``steps[failed.message]``, ``steps[id]``, ``steps[status]`` -
                **date:** ``context.person.leavingDate``, ``context.person.startDate``, ``context.task.dueDate``,
                ``createdDtm``, ``lastModifiedDtm``, ``steps[completed.dtm]``, ``steps[failed.dtm]``,
                ``steps[waiting.dtm]``, ``steps[waiting.untilDtm]``, ``waitingUntilDtm`` - **boolean:** ``deleted``
                **Filter examples** - ``status eq "Waiting"`` — Runs that are currently waiting for input -
                ``steps[status eq "Waiting"]`` — Runs with a step that is waiting - ``context.person.email eq
                "new.starter@example.com"`` — Runs whose context person has the given email - ``createdDtm ge
                "2022-01-01"`` — Runs created on or after 1 Jan 2022 - ``not (waitingUntilDtm pr)`` — Runs that are not
                waiting until a future time
            q: Free-text search across the resource's displayable fields.
            since: Only return items modified at or after this ISO-8601 timestamp.
            until: Only return items modified at or before this ISO-8601 timestamp.
            after: Opaque pagination cursor supplied by SaaS Manager via the ``link`` response header and the ``next``
                field.
            limit: Maximum number of items to return per page (default 100, maximum 1000).
            variables: A comma-separated list of workflow variable IDs whose values should be included in each run's
                context. Values are omitted unless requested here. Reading a secret (password) variable additionally
                requires the ``Workflows.Runs.ReadSecrets`` scope.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: Bad Request Not Found Unauthorized Forbidden ``error`` is ``ErrorSaaSManagerApplicationsApi |
                RawError``."""
        return unwrap(
            self._with_raw_response.get_api_workflows_v1_by_workflow_id_runs(
                workflow_id,
                filter_=filter_,
                q=q,
                since=since,
                until=until,
                after=after,
                limit=limit,
                variables=variables,
                request_options=request_options,
            ),
        )

    def get_api_workflows_v1_by_workflow_id_runs_by_run_id(
        self,
        workflow_id: str,
        run_id: str,
        *,
        variables: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> WorkflowRunPage:
        """Returns the run with the given ID for the workflow, including its context and step states, inside a one-item
        result page (empty if no run has that ID). The ``variables`` query parameter and the
        ``Workflows.Runs.ReadSecrets`` scope behave as for listing runs.

        **Required scope:** ``Workflows.Runs.Read`` (Read-only access to workflow runs)

        Args:
            workflow_id: Value sent with the request.
            run_id: Value sent with the request.
            variables: A comma-separated list of workflow variable IDs whose values should be included in each run's
                context. Values are omitted unless requested here. Reading a secret (password) variable additionally
                requires the ``Workflows.Runs.ReadSecrets`` scope.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: Bad Request Not Found Unauthorized Forbidden ``error`` is ``ErrorSaaSManagerApplicationsApi |
                RawError``."""
        return unwrap(
            self._with_raw_response.get_api_workflows_v1_by_workflow_id_runs_by_run_id(
                workflow_id, run_id, variables=variables, request_options=request_options
            ),
        )

    def post_api_workflows_v1_by_workflow_id_runs_by_run_id_fired_signals_by_activity_id_by_signal_name(
        self,
        workflow_id: str,
        run_id: str,
        activity_id: str,
        signal_name: str,
        *,
        iteration_id: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Fires a named signal (for example an approval or rejection) on a workflow step that is currently waiting for
        input, allowing the run to continue. The valid signals for a waiting step — and the URL to call to fire each one
        — are listed under the step's ``waiting.actions`` in the run's response, so a client can simply ``POST`` to the
        supplied ``href``.

        Returns ``200`` when the signal was fired and the run advanced. Returns ``409`` if the step is no longer waiting
        (for example it has already been signalled or has timed out), and ``404`` if the run or workflow cannot be
        found.

        **Required scope:** ``Workflows.Runs.Execute`` (Execute workflow run actions)

        Args:
            workflow_id: The workflow's ID.
            run_id: The run's ID.
            activity_id: The ID of the waiting step the signal is fired on.
            signal_name: The name of the signal to fire (one of the step's waiting actions).
            iteration_id: Optional iteration ID, for a step inside a loop.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: Bad Request Not Found Conflict Unauthorized Forbidden ``error`` is
                ``ErrorSaaSManagerApplicationsApi | RawError``."""
        return unwrap(
            self._with_raw_response.post_api_workflows_v1_by_workflow_id_runs_by_run_id_fired_signals_by_activity_id_by_signal_name(
                workflow_id,
                run_id,
                activity_id,
                signal_name,
                iteration_id=iteration_id,
                request_options=request_options,
            ),
        )

    @property
    def with_raw_response(self) -> WorkflowsWithRawResponse:
        return self._with_raw_response


class AsyncWorkflows:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncWorkflowsWithRawResponse(client, server, auth)

    async def get_api_workflows_v1(
        self,
        *,
        filter_: str | None = None,
        q: str | None = None,
        since: RFC3339DateTime | None = None,
        until: RFC3339DateTime | None = None,
        after: str | None = None,
        limit: int | None = 100,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> WorkflowPage:
        """Returns a paginated list of the published workflows in your organization, including each workflow's trigger
        and steps. Use ``filter`` and ``q`` to narrow the results, and follow the ``next`` link (also provided in the
        ``link`` response header) to page through large result sets.

        **Required scope:** ``Workflows.Read`` (Read-only access to workflow definitions)

        Args:
            filter_: A SCIM-style filter expression restricting the items returned. See the Filtering section of the
                introduction for the operators and syntax; the filterable fields are listed per resource. **Filterable
                fields** - **string:** ``createdBy.email``, ``createdBy.name``, ``createdBy.userId``, ``id``,
                ``lastModifiedBy.email``, ``lastModifiedBy.name``, ``lastModifiedBy.userId``, ``name``,
                ``steps[customName]``, ``steps[id]``, ``steps[name]``, ``steps[type]``, ``trigger.dayOfWeek``,
                ``trigger.id``, ``trigger.name``, ``trigger.period``, ``trigger.type`` - **number:**
                ``trigger.everyNPeriods``, ``trigger.hour`` - **date:** ``createdDtm``, ``lastModifiedDtm``,
                ``trigger.startDate`` - **boolean:** ``deleted``, ``enabled`` **Filter examples** - ``name eq
                "Onboarding workflow"`` — The workflow named "Onboarding workflow" - ``name sw "Contr"`` — Workflows
                whose name starts with "Contr", e.g. "Contractor offboarding" - ``trigger.type eq "PersonFilter"`` —
                Workflows triggered by a person filter - ``enabled eq true`` — Workflows that are enabled -
                ``lastModifiedDtm ge "2022-01-01"`` — Workflows modified on or after 1 Jan 2022 - ``deleted eq true`` —
                Show deleted workflows (excluded by default)
            q: Free-text search across the resource's displayable fields.
            since: Only return items modified at or after this ISO-8601 timestamp.
            until: Only return items modified at or before this ISO-8601 timestamp.
            after: Opaque pagination cursor supplied by SaaS Manager via the ``link`` response header and the ``next``
                field.
            limit: Maximum number of items to return per page (default 100, maximum 1000).
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: Bad Request Unauthorized Forbidden ``error`` is ``ErrorSaaSManagerApplicationsApi | RawError``."""
        return unwrap(
            await self._with_raw_response.get_api_workflows_v1(
                filter_=filter_,
                q=q,
                since=since,
                until=until,
                after=after,
                limit=limit,
                request_options=request_options,
            ),
        )

    async def get_api_workflows_v1_by_workflow_id(
        self, workflow_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> WorkflowPage:
        """Returns the published workflow with the given ID, including its trigger and steps. The workflow is returned
        inside a one-item result page (empty if no workflow has that ID).

        **Required scope:** ``Workflows.Read`` (Read-only access to workflow definitions)

        Args:
            workflow_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: Bad Request Unauthorized Forbidden ``error`` is ``ErrorSaaSManagerApplicationsApi | RawError``."""
        return unwrap(
            await self._with_raw_response.get_api_workflows_v1_by_workflow_id(
                workflow_id, request_options=request_options
            ),
        )

    async def get_api_workflows_v1_by_workflow_id_runs(
        self,
        workflow_id: str,
        *,
        filter_: str | None = None,
        q: str | None = None,
        since: RFC3339DateTime | None = None,
        until: RFC3339DateTime | None = None,
        after: str | None = None,
        limit: int | None = 100,
        variables: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> WorkflowRunPage:
        """Returns a paginated list of the runs (individual executions) of a workflow, including the run's context,
        current step states and any waiting actions. Use ``filter`` and ``q`` to narrow the results, and follow the
        ``next`` link to page through large result sets.

        **Variables:** workflow variable values are not returned by default. Pass the ``variables`` query parameter — a
        comma-separated list of variable IDs — to include those variables' values in each run's context. Reading the
        value of a **secret** (password) variable additionally requires the ``Workflows.Runs.ReadSecrets`` scope;
        requesting a secret variable without it returns ``401``.

        **Required scope:** ``Workflows.Runs.Read`` (Read-only access to workflow runs)

        Args:
            workflow_id: Value sent with the request.
            filter_: A SCIM-style filter expression restricting the items returned. See the Filtering section of the
                introduction for the operators and syntax; the filterable fields are listed per resource. **Filterable
                fields** - **string:** ``context.app.id``, ``context.app.name``, ``context.appUser.appId``,
                ``context.appUser.appInstanceName``, ``context.appUser.appName``, ``context.appUser.id``,
                ``context.appUser.primaryExternalEmail``, ``context.appUser.primaryExternalId``,
                ``context.appUser.userEmail``, ``context.appUser.userId``, ``context.appUser.userName``,
                ``context.person.email``, ``context.person.id``, ``context.person.lineManager.email``,
                ``context.person.lineManager.id``, ``context.person.lineManager.name``, ``context.person.name``,
                ``context.task.appliesToItemId``, ``context.task.appliesToItemName``, ``context.task.appliesToType``,
                ``context.task.assignedTo.email``, ``context.task.assignedTo.id``, ``context.task.assignedTo.name``,
                ``context.task.description``, ``context.task.id``, ``context.task.owner.email``,
                ``context.task.owner.id``, ``context.task.owner.name``, ``context.task.status``,
                ``context.task.taskTypeId``, ``context.task.title``, ``createdBy.email``, ``createdBy.name``,
                ``createdBy.userId``, ``id``, ``lastModifiedBy.email``, ``lastModifiedBy.name``,
                ``lastModifiedBy.userId``, ``status``, ``steps[failed.message]``, ``steps[id]``, ``steps[status]`` -
                **date:** ``context.person.leavingDate``, ``context.person.startDate``, ``context.task.dueDate``,
                ``createdDtm``, ``lastModifiedDtm``, ``steps[completed.dtm]``, ``steps[failed.dtm]``,
                ``steps[waiting.dtm]``, ``steps[waiting.untilDtm]``, ``waitingUntilDtm`` - **boolean:** ``deleted``
                **Filter examples** - ``status eq "Waiting"`` — Runs that are currently waiting for input -
                ``steps[status eq "Waiting"]`` — Runs with a step that is waiting - ``context.person.email eq
                "new.starter@example.com"`` — Runs whose context person has the given email - ``createdDtm ge
                "2022-01-01"`` — Runs created on or after 1 Jan 2022 - ``not (waitingUntilDtm pr)`` — Runs that are not
                waiting until a future time
            q: Free-text search across the resource's displayable fields.
            since: Only return items modified at or after this ISO-8601 timestamp.
            until: Only return items modified at or before this ISO-8601 timestamp.
            after: Opaque pagination cursor supplied by SaaS Manager via the ``link`` response header and the ``next``
                field.
            limit: Maximum number of items to return per page (default 100, maximum 1000).
            variables: A comma-separated list of workflow variable IDs whose values should be included in each run's
                context. Values are omitted unless requested here. Reading a secret (password) variable additionally
                requires the ``Workflows.Runs.ReadSecrets`` scope.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: Bad Request Not Found Unauthorized Forbidden ``error`` is ``ErrorSaaSManagerApplicationsApi |
                RawError``."""
        return unwrap(
            await self._with_raw_response.get_api_workflows_v1_by_workflow_id_runs(
                workflow_id,
                filter_=filter_,
                q=q,
                since=since,
                until=until,
                after=after,
                limit=limit,
                variables=variables,
                request_options=request_options,
            ),
        )

    async def get_api_workflows_v1_by_workflow_id_runs_by_run_id(
        self,
        workflow_id: str,
        run_id: str,
        *,
        variables: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> WorkflowRunPage:
        """Returns the run with the given ID for the workflow, including its context and step states, inside a one-item
        result page (empty if no run has that ID). The ``variables`` query parameter and the
        ``Workflows.Runs.ReadSecrets`` scope behave as for listing runs.

        **Required scope:** ``Workflows.Runs.Read`` (Read-only access to workflow runs)

        Args:
            workflow_id: Value sent with the request.
            run_id: Value sent with the request.
            variables: A comma-separated list of workflow variable IDs whose values should be included in each run's
                context. Values are omitted unless requested here. Reading a secret (password) variable additionally
                requires the ``Workflows.Runs.ReadSecrets`` scope.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: Bad Request Not Found Unauthorized Forbidden ``error`` is ``ErrorSaaSManagerApplicationsApi |
                RawError``."""
        return unwrap(
            await self._with_raw_response.get_api_workflows_v1_by_workflow_id_runs_by_run_id(
                workflow_id, run_id, variables=variables, request_options=request_options
            ),
        )

    async def post_api_workflows_v1_by_workflow_id_runs_by_run_id_fired_signals_by_activity_id_by_signal_name(
        self,
        workflow_id: str,
        run_id: str,
        activity_id: str,
        signal_name: str,
        *,
        iteration_id: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Fires a named signal (for example an approval or rejection) on a workflow step that is currently waiting for
        input, allowing the run to continue. The valid signals for a waiting step — and the URL to call to fire each one
        — are listed under the step's ``waiting.actions`` in the run's response, so a client can simply ``POST`` to the
        supplied ``href``.

        Returns ``200`` when the signal was fired and the run advanced. Returns ``409`` if the step is no longer waiting
        (for example it has already been signalled or has timed out), and ``404`` if the run or workflow cannot be
        found.

        **Required scope:** ``Workflows.Runs.Execute`` (Execute workflow run actions)

        Args:
            workflow_id: The workflow's ID.
            run_id: The run's ID.
            activity_id: The ID of the waiting step the signal is fired on.
            signal_name: The name of the signal to fire (one of the step's waiting actions).
            iteration_id: Optional iteration ID, for a step inside a loop.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: Bad Request Not Found Conflict Unauthorized Forbidden ``error`` is
                ``ErrorSaaSManagerApplicationsApi | RawError``."""
        return unwrap(
            await self._with_raw_response.post_api_workflows_v1_by_workflow_id_runs_by_run_id_fired_signals_by_activity_id_by_signal_name(
                workflow_id,
                run_id,
                activity_id,
                signal_name,
                iteration_id=iteration_id,
                request_options=request_options,
            ),
        )

    @property
    def with_raw_response(self) -> AsyncWorkflowsWithRawResponse:
        return self._with_raw_response


class WorkflowsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def get_api_workflows_v1(
        self,
        *,
        filter_: str | None = None,
        q: str | None = None,
        since: RFC3339DateTime | None = None,
        until: RFC3339DateTime | None = None,
        after: str | None = None,
        limit: int | None = 100,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[WorkflowPage, GetApiWorkflowsV1ErrorBody]:
        """Returns a paginated list of the published workflows in your organization, including each workflow's trigger
        and steps. Use ``filter`` and ``q`` to narrow the results, and follow the ``next`` link (also provided in the
        ``link`` response header) to page through large result sets.

        **Required scope:** ``Workflows.Read`` (Read-only access to workflow definitions)

        Args:
            filter_: A SCIM-style filter expression restricting the items returned. See the Filtering section of the
                introduction for the operators and syntax; the filterable fields are listed per resource. **Filterable
                fields** - **string:** ``createdBy.email``, ``createdBy.name``, ``createdBy.userId``, ``id``,
                ``lastModifiedBy.email``, ``lastModifiedBy.name``, ``lastModifiedBy.userId``, ``name``,
                ``steps[customName]``, ``steps[id]``, ``steps[name]``, ``steps[type]``, ``trigger.dayOfWeek``,
                ``trigger.id``, ``trigger.name``, ``trigger.period``, ``trigger.type`` - **number:**
                ``trigger.everyNPeriods``, ``trigger.hour`` - **date:** ``createdDtm``, ``lastModifiedDtm``,
                ``trigger.startDate`` - **boolean:** ``deleted``, ``enabled`` **Filter examples** - ``name eq
                "Onboarding workflow"`` — The workflow named "Onboarding workflow" - ``name sw "Contr"`` — Workflows
                whose name starts with "Contr", e.g. "Contractor offboarding" - ``trigger.type eq "PersonFilter"`` —
                Workflows triggered by a person filter - ``enabled eq true`` — Workflows that are enabled -
                ``lastModifiedDtm ge "2022-01-01"`` — Workflows modified on or after 1 Jan 2022 - ``deleted eq true`` —
                Show deleted workflows (excluded by default)
            q: Free-text search across the resource's displayable fields.
            since: Only return items modified at or after this ISO-8601 timestamp.
            until: Only return items modified at or before this ISO-8601 timestamp.
            after: Opaque pagination cursor supplied by SaaS Manager via the ``link`` response header and the ``next``
                field.
            limit: Maximum number of items to return per page (default 100, maximum 1000).
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default_saa_s_manager_applications_api("/api/workflows/v1"),
            query_params=[
                param[str | None]("filter", filter_),
                param[str | None]("q", q),
                param[RFC3339DateTime | None]("since", since),
                param[RFC3339DateTime | None]("until", until),
                param[str | None]("after", after),
                param[int | None]("limit", limit),
            ],
            auth_scheme=AnySchemes(
                self._auth.oauth2_authorization_code, for_scopes(self._auth.oauth2_client_credentials, "Workflows.Read")
            ),
            decoder=json_decoder[WorkflowPage],
            error_mapper=get_api_workflows_v1_error_mapper,
            request_options=request_options,
        )

    def get_api_workflows_v1_by_workflow_id(
        self, workflow_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[WorkflowPage, GetApiWorkflowsV1ByWorkflowIdErrorBody]:
        """Returns the published workflow with the given ID, including its trigger and steps. The workflow is returned
        inside a one-item result page (empty if no workflow has that ID).

        **Required scope:** ``Workflows.Read`` (Read-only access to workflow definitions)

        Args:
            workflow_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default_saa_s_manager_applications_api("/api/workflows/v1/{workflowId}"),
            path_params=[param[str]("workflowId", workflow_id)],
            auth_scheme=AnySchemes(
                self._auth.oauth2_authorization_code, for_scopes(self._auth.oauth2_client_credentials, "Workflows.Read")
            ),
            decoder=json_decoder[WorkflowPage],
            error_mapper=get_api_workflows_v1_by_workflow_id_error_mapper,
            request_options=request_options,
        )

    def get_api_workflows_v1_by_workflow_id_runs(
        self,
        workflow_id: str,
        *,
        filter_: str | None = None,
        q: str | None = None,
        since: RFC3339DateTime | None = None,
        until: RFC3339DateTime | None = None,
        after: str | None = None,
        limit: int | None = 100,
        variables: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[WorkflowRunPage, GetApiWorkflowsV1ByWorkflowIdRunsErrorBody]:
        """Returns a paginated list of the runs (individual executions) of a workflow, including the run's context,
        current step states and any waiting actions. Use ``filter`` and ``q`` to narrow the results, and follow the
        ``next`` link to page through large result sets.

        **Variables:** workflow variable values are not returned by default. Pass the ``variables`` query parameter — a
        comma-separated list of variable IDs — to include those variables' values in each run's context. Reading the
        value of a **secret** (password) variable additionally requires the ``Workflows.Runs.ReadSecrets`` scope;
        requesting a secret variable without it returns ``401``.

        **Required scope:** ``Workflows.Runs.Read`` (Read-only access to workflow runs)

        Args:
            workflow_id: Value sent with the request.
            filter_: A SCIM-style filter expression restricting the items returned. See the Filtering section of the
                introduction for the operators and syntax; the filterable fields are listed per resource. **Filterable
                fields** - **string:** ``context.app.id``, ``context.app.name``, ``context.appUser.appId``,
                ``context.appUser.appInstanceName``, ``context.appUser.appName``, ``context.appUser.id``,
                ``context.appUser.primaryExternalEmail``, ``context.appUser.primaryExternalId``,
                ``context.appUser.userEmail``, ``context.appUser.userId``, ``context.appUser.userName``,
                ``context.person.email``, ``context.person.id``, ``context.person.lineManager.email``,
                ``context.person.lineManager.id``, ``context.person.lineManager.name``, ``context.person.name``,
                ``context.task.appliesToItemId``, ``context.task.appliesToItemName``, ``context.task.appliesToType``,
                ``context.task.assignedTo.email``, ``context.task.assignedTo.id``, ``context.task.assignedTo.name``,
                ``context.task.description``, ``context.task.id``, ``context.task.owner.email``,
                ``context.task.owner.id``, ``context.task.owner.name``, ``context.task.status``,
                ``context.task.taskTypeId``, ``context.task.title``, ``createdBy.email``, ``createdBy.name``,
                ``createdBy.userId``, ``id``, ``lastModifiedBy.email``, ``lastModifiedBy.name``,
                ``lastModifiedBy.userId``, ``status``, ``steps[failed.message]``, ``steps[id]``, ``steps[status]`` -
                **date:** ``context.person.leavingDate``, ``context.person.startDate``, ``context.task.dueDate``,
                ``createdDtm``, ``lastModifiedDtm``, ``steps[completed.dtm]``, ``steps[failed.dtm]``,
                ``steps[waiting.dtm]``, ``steps[waiting.untilDtm]``, ``waitingUntilDtm`` - **boolean:** ``deleted``
                **Filter examples** - ``status eq "Waiting"`` — Runs that are currently waiting for input -
                ``steps[status eq "Waiting"]`` — Runs with a step that is waiting - ``context.person.email eq
                "new.starter@example.com"`` — Runs whose context person has the given email - ``createdDtm ge
                "2022-01-01"`` — Runs created on or after 1 Jan 2022 - ``not (waitingUntilDtm pr)`` — Runs that are not
                waiting until a future time
            q: Free-text search across the resource's displayable fields.
            since: Only return items modified at or after this ISO-8601 timestamp.
            until: Only return items modified at or before this ISO-8601 timestamp.
            after: Opaque pagination cursor supplied by SaaS Manager via the ``link`` response header and the ``next``
                field.
            limit: Maximum number of items to return per page (default 100, maximum 1000).
            variables: A comma-separated list of workflow variable IDs whose values should be included in each run's
                context. Values are omitted unless requested here. Reading a secret (password) variable additionally
                requires the ``Workflows.Runs.ReadSecrets`` scope.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default_saa_s_manager_applications_api("/api/workflows/v1/{workflowId}/runs"),
            path_params=[param[str]("workflowId", workflow_id)],
            query_params=[
                param[str | None]("filter", filter_),
                param[str | None]("q", q),
                param[RFC3339DateTime | None]("since", since),
                param[RFC3339DateTime | None]("until", until),
                param[str | None]("after", after),
                param[int | None]("limit", limit),
                param[str | None]("variables", variables),
            ],
            auth_scheme=AnySchemes(
                self._auth.oauth2_authorization_code,
                for_scopes(self._auth.oauth2_client_credentials, "Workflows.Runs.Read"),
            ),
            decoder=json_decoder[WorkflowRunPage],
            error_mapper=get_api_workflows_v1_by_workflow_id_runs_error_mapper,
            request_options=request_options,
        )

    def get_api_workflows_v1_by_workflow_id_runs_by_run_id(
        self,
        workflow_id: str,
        run_id: str,
        *,
        variables: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[WorkflowRunPage, GetApiWorkflowsV1ByWorkflowIdRunsByRunIdErrorBody]:
        """Returns the run with the given ID for the workflow, including its context and step states, inside a one-item
        result page (empty if no run has that ID). The ``variables`` query parameter and the
        ``Workflows.Runs.ReadSecrets`` scope behave as for listing runs.

        **Required scope:** ``Workflows.Runs.Read`` (Read-only access to workflow runs)

        Args:
            workflow_id: Value sent with the request.
            run_id: Value sent with the request.
            variables: A comma-separated list of workflow variable IDs whose values should be included in each run's
                context. Values are omitted unless requested here. Reading a secret (password) variable additionally
                requires the ``Workflows.Runs.ReadSecrets`` scope.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default_saa_s_manager_applications_api(
                "/api/workflows/v1/{workflowId}/runs/{runId}"
            ),
            path_params=[param[str]("workflowId", workflow_id), param[str]("runId", run_id)],
            query_params=[param[str | None]("variables", variables)],
            auth_scheme=AnySchemes(
                self._auth.oauth2_authorization_code,
                for_scopes(self._auth.oauth2_client_credentials, "Workflows.Runs.Read"),
            ),
            decoder=json_decoder[WorkflowRunPage],
            error_mapper=get_api_workflows_v1_by_workflow_id_runs_by_run_id_error_mapper,
            request_options=request_options,
        )

    def post_api_workflows_v1_by_workflow_id_runs_by_run_id_fired_signals_by_activity_id_by_signal_name(
        self,
        workflow_id: str,
        run_id: str,
        activity_id: str,
        signal_name: str,
        *,
        iteration_id: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, PostApiWorkflowsV1ByWorkflowIdRunsByRunIdFiredSignalsByActivityIdBySignalNameErrorBody]:
        """Fires a named signal (for example an approval or rejection) on a workflow step that is currently waiting for
        input, allowing the run to continue. The valid signals for a waiting step — and the URL to call to fire each one
        — are listed under the step's ``waiting.actions`` in the run's response, so a client can simply ``POST`` to the
        supplied ``href``.

        Returns ``200`` when the signal was fired and the run advanced. Returns ``409`` if the step is no longer waiting
        (for example it has already been signalled or has timed out), and ``404`` if the run or workflow cannot be
        found.

        **Required scope:** ``Workflows.Runs.Execute`` (Execute workflow run actions)

        Args:
            workflow_id: The workflow's ID.
            run_id: The run's ID.
            activity_id: The ID of the waiting step the signal is fired on.
            signal_name: The name of the signal to fire (one of the step's waiting actions).
            iteration_id: Optional iteration ID, for a step inside a loop.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_saa_s_manager_applications_api(
                "/api/workflows/v1/{workflowId}/runs/{runId}/firedSignals/{activityId}/{signalName}"
            ),
            path_params=[
                param[str]("workflowId", workflow_id),
                param[str]("runId", run_id),
                param[str]("activityId", activity_id),
                param[str]("signalName", signal_name),
            ],
            query_params=[param[str | None]("iterationId", iteration_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=AnySchemes(
                self._auth.oauth2_authorization_code,
                for_scopes(self._auth.oauth2_client_credentials, "Workflows.Runs.Execute"),
            ),
            decoder=empty_response,
            error_mapper=post_api_workflows_v1_by_workflow_id_runs_by_run_id_fired_signals_by_activity_id_by_signal_name_error_mapper,
            request_options=request_options,
        )


class AsyncWorkflowsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def get_api_workflows_v1(
        self,
        *,
        filter_: str | None = None,
        q: str | None = None,
        since: RFC3339DateTime | None = None,
        until: RFC3339DateTime | None = None,
        after: str | None = None,
        limit: int | None = 100,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[WorkflowPage, GetApiWorkflowsV1ErrorBody]:
        """Returns a paginated list of the published workflows in your organization, including each workflow's trigger
        and steps. Use ``filter`` and ``q`` to narrow the results, and follow the ``next`` link (also provided in the
        ``link`` response header) to page through large result sets.

        **Required scope:** ``Workflows.Read`` (Read-only access to workflow definitions)

        Args:
            filter_: A SCIM-style filter expression restricting the items returned. See the Filtering section of the
                introduction for the operators and syntax; the filterable fields are listed per resource. **Filterable
                fields** - **string:** ``createdBy.email``, ``createdBy.name``, ``createdBy.userId``, ``id``,
                ``lastModifiedBy.email``, ``lastModifiedBy.name``, ``lastModifiedBy.userId``, ``name``,
                ``steps[customName]``, ``steps[id]``, ``steps[name]``, ``steps[type]``, ``trigger.dayOfWeek``,
                ``trigger.id``, ``trigger.name``, ``trigger.period``, ``trigger.type`` - **number:**
                ``trigger.everyNPeriods``, ``trigger.hour`` - **date:** ``createdDtm``, ``lastModifiedDtm``,
                ``trigger.startDate`` - **boolean:** ``deleted``, ``enabled`` **Filter examples** - ``name eq
                "Onboarding workflow"`` — The workflow named "Onboarding workflow" - ``name sw "Contr"`` — Workflows
                whose name starts with "Contr", e.g. "Contractor offboarding" - ``trigger.type eq "PersonFilter"`` —
                Workflows triggered by a person filter - ``enabled eq true`` — Workflows that are enabled -
                ``lastModifiedDtm ge "2022-01-01"`` — Workflows modified on or after 1 Jan 2022 - ``deleted eq true`` —
                Show deleted workflows (excluded by default)
            q: Free-text search across the resource's displayable fields.
            since: Only return items modified at or after this ISO-8601 timestamp.
            until: Only return items modified at or before this ISO-8601 timestamp.
            after: Opaque pagination cursor supplied by SaaS Manager via the ``link`` response header and the ``next``
                field.
            limit: Maximum number of items to return per page (default 100, maximum 1000).
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default_saa_s_manager_applications_api("/api/workflows/v1"),
            query_params=[
                param[str | None]("filter", filter_),
                param[str | None]("q", q),
                param[RFC3339DateTime | None]("since", since),
                param[RFC3339DateTime | None]("until", until),
                param[str | None]("after", after),
                param[int | None]("limit", limit),
            ],
            auth_scheme=AsyncAnySchemes(
                self._auth.oauth2_authorization_code, for_scopes(self._auth.oauth2_client_credentials, "Workflows.Read")
            ),
            decoder=async_json_decoder[WorkflowPage],
            error_mapper=get_api_workflows_v1_error_mapper,
            request_options=request_options,
        )

    async def get_api_workflows_v1_by_workflow_id(
        self, workflow_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[WorkflowPage, GetApiWorkflowsV1ByWorkflowIdErrorBody]:
        """Returns the published workflow with the given ID, including its trigger and steps. The workflow is returned
        inside a one-item result page (empty if no workflow has that ID).

        **Required scope:** ``Workflows.Read`` (Read-only access to workflow definitions)

        Args:
            workflow_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default_saa_s_manager_applications_api("/api/workflows/v1/{workflowId}"),
            path_params=[param[str]("workflowId", workflow_id)],
            auth_scheme=AsyncAnySchemes(
                self._auth.oauth2_authorization_code, for_scopes(self._auth.oauth2_client_credentials, "Workflows.Read")
            ),
            decoder=async_json_decoder[WorkflowPage],
            error_mapper=get_api_workflows_v1_by_workflow_id_error_mapper,
            request_options=request_options,
        )

    async def get_api_workflows_v1_by_workflow_id_runs(
        self,
        workflow_id: str,
        *,
        filter_: str | None = None,
        q: str | None = None,
        since: RFC3339DateTime | None = None,
        until: RFC3339DateTime | None = None,
        after: str | None = None,
        limit: int | None = 100,
        variables: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[WorkflowRunPage, GetApiWorkflowsV1ByWorkflowIdRunsErrorBody]:
        """Returns a paginated list of the runs (individual executions) of a workflow, including the run's context,
        current step states and any waiting actions. Use ``filter`` and ``q`` to narrow the results, and follow the
        ``next`` link to page through large result sets.

        **Variables:** workflow variable values are not returned by default. Pass the ``variables`` query parameter — a
        comma-separated list of variable IDs — to include those variables' values in each run's context. Reading the
        value of a **secret** (password) variable additionally requires the ``Workflows.Runs.ReadSecrets`` scope;
        requesting a secret variable without it returns ``401``.

        **Required scope:** ``Workflows.Runs.Read`` (Read-only access to workflow runs)

        Args:
            workflow_id: Value sent with the request.
            filter_: A SCIM-style filter expression restricting the items returned. See the Filtering section of the
                introduction for the operators and syntax; the filterable fields are listed per resource. **Filterable
                fields** - **string:** ``context.app.id``, ``context.app.name``, ``context.appUser.appId``,
                ``context.appUser.appInstanceName``, ``context.appUser.appName``, ``context.appUser.id``,
                ``context.appUser.primaryExternalEmail``, ``context.appUser.primaryExternalId``,
                ``context.appUser.userEmail``, ``context.appUser.userId``, ``context.appUser.userName``,
                ``context.person.email``, ``context.person.id``, ``context.person.lineManager.email``,
                ``context.person.lineManager.id``, ``context.person.lineManager.name``, ``context.person.name``,
                ``context.task.appliesToItemId``, ``context.task.appliesToItemName``, ``context.task.appliesToType``,
                ``context.task.assignedTo.email``, ``context.task.assignedTo.id``, ``context.task.assignedTo.name``,
                ``context.task.description``, ``context.task.id``, ``context.task.owner.email``,
                ``context.task.owner.id``, ``context.task.owner.name``, ``context.task.status``,
                ``context.task.taskTypeId``, ``context.task.title``, ``createdBy.email``, ``createdBy.name``,
                ``createdBy.userId``, ``id``, ``lastModifiedBy.email``, ``lastModifiedBy.name``,
                ``lastModifiedBy.userId``, ``status``, ``steps[failed.message]``, ``steps[id]``, ``steps[status]`` -
                **date:** ``context.person.leavingDate``, ``context.person.startDate``, ``context.task.dueDate``,
                ``createdDtm``, ``lastModifiedDtm``, ``steps[completed.dtm]``, ``steps[failed.dtm]``,
                ``steps[waiting.dtm]``, ``steps[waiting.untilDtm]``, ``waitingUntilDtm`` - **boolean:** ``deleted``
                **Filter examples** - ``status eq "Waiting"`` — Runs that are currently waiting for input -
                ``steps[status eq "Waiting"]`` — Runs with a step that is waiting - ``context.person.email eq
                "new.starter@example.com"`` — Runs whose context person has the given email - ``createdDtm ge
                "2022-01-01"`` — Runs created on or after 1 Jan 2022 - ``not (waitingUntilDtm pr)`` — Runs that are not
                waiting until a future time
            q: Free-text search across the resource's displayable fields.
            since: Only return items modified at or after this ISO-8601 timestamp.
            until: Only return items modified at or before this ISO-8601 timestamp.
            after: Opaque pagination cursor supplied by SaaS Manager via the ``link`` response header and the ``next``
                field.
            limit: Maximum number of items to return per page (default 100, maximum 1000).
            variables: A comma-separated list of workflow variable IDs whose values should be included in each run's
                context. Values are omitted unless requested here. Reading a secret (password) variable additionally
                requires the ``Workflows.Runs.ReadSecrets`` scope.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default_saa_s_manager_applications_api("/api/workflows/v1/{workflowId}/runs"),
            path_params=[param[str]("workflowId", workflow_id)],
            query_params=[
                param[str | None]("filter", filter_),
                param[str | None]("q", q),
                param[RFC3339DateTime | None]("since", since),
                param[RFC3339DateTime | None]("until", until),
                param[str | None]("after", after),
                param[int | None]("limit", limit),
                param[str | None]("variables", variables),
            ],
            auth_scheme=AsyncAnySchemes(
                self._auth.oauth2_authorization_code,
                for_scopes(self._auth.oauth2_client_credentials, "Workflows.Runs.Read"),
            ),
            decoder=async_json_decoder[WorkflowRunPage],
            error_mapper=get_api_workflows_v1_by_workflow_id_runs_error_mapper,
            request_options=request_options,
        )

    async def get_api_workflows_v1_by_workflow_id_runs_by_run_id(
        self,
        workflow_id: str,
        run_id: str,
        *,
        variables: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[WorkflowRunPage, GetApiWorkflowsV1ByWorkflowIdRunsByRunIdErrorBody]:
        """Returns the run with the given ID for the workflow, including its context and step states, inside a one-item
        result page (empty if no run has that ID). The ``variables`` query parameter and the
        ``Workflows.Runs.ReadSecrets`` scope behave as for listing runs.

        **Required scope:** ``Workflows.Runs.Read`` (Read-only access to workflow runs)

        Args:
            workflow_id: Value sent with the request.
            run_id: Value sent with the request.
            variables: A comma-separated list of workflow variable IDs whose values should be included in each run's
                context. Values are omitted unless requested here. Reading a secret (password) variable additionally
                requires the ``Workflows.Runs.ReadSecrets`` scope.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default_saa_s_manager_applications_api(
                "/api/workflows/v1/{workflowId}/runs/{runId}"
            ),
            path_params=[param[str]("workflowId", workflow_id), param[str]("runId", run_id)],
            query_params=[param[str | None]("variables", variables)],
            auth_scheme=AsyncAnySchemes(
                self._auth.oauth2_authorization_code,
                for_scopes(self._auth.oauth2_client_credentials, "Workflows.Runs.Read"),
            ),
            decoder=async_json_decoder[WorkflowRunPage],
            error_mapper=get_api_workflows_v1_by_workflow_id_runs_by_run_id_error_mapper,
            request_options=request_options,
        )

    async def post_api_workflows_v1_by_workflow_id_runs_by_run_id_fired_signals_by_activity_id_by_signal_name(
        self,
        workflow_id: str,
        run_id: str,
        activity_id: str,
        signal_name: str,
        *,
        iteration_id: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, PostApiWorkflowsV1ByWorkflowIdRunsByRunIdFiredSignalsByActivityIdBySignalNameErrorBody]:
        """Fires a named signal (for example an approval or rejection) on a workflow step that is currently waiting for
        input, allowing the run to continue. The valid signals for a waiting step — and the URL to call to fire each one
        — are listed under the step's ``waiting.actions`` in the run's response, so a client can simply ``POST`` to the
        supplied ``href``.

        Returns ``200`` when the signal was fired and the run advanced. Returns ``409`` if the step is no longer waiting
        (for example it has already been signalled or has timed out), and ``404`` if the run or workflow cannot be
        found.

        **Required scope:** ``Workflows.Runs.Execute`` (Execute workflow run actions)

        Args:
            workflow_id: The workflow's ID.
            run_id: The run's ID.
            activity_id: The ID of the waiting step the signal is fired on.
            signal_name: The name of the signal to fire (one of the step's waiting actions).
            iteration_id: Optional iteration ID, for a step inside a loop.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_saa_s_manager_applications_api(
                "/api/workflows/v1/{workflowId}/runs/{runId}/firedSignals/{activityId}/{signalName}"
            ),
            path_params=[
                param[str]("workflowId", workflow_id),
                param[str]("runId", run_id),
                param[str]("activityId", activity_id),
                param[str]("signalName", signal_name),
            ],
            query_params=[param[str | None]("iterationId", iteration_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=AsyncAnySchemes(
                self._auth.oauth2_authorization_code,
                for_scopes(self._auth.oauth2_client_credentials, "Workflows.Runs.Execute"),
            ),
            decoder=async_empty_response,
            error_mapper=post_api_workflows_v1_by_workflow_id_runs_by_run_id_fired_signals_by_activity_id_by_signal_name_error_mapper,
            request_options=request_options,
        )
