# ProjectOS Integration Model

**Document Purpose:** Define what constitutes a real integration in ProjectOS, the requirements every integration must satisfy, how integrations are governed, and how failures are handled.

**Owner:** ProjectOS Core Maintainers
**Last Updated:** 2026-03-12
**Status:** Active (Definition phase -- no integration runtime exists yet; see GAP-010)

---

## 1. Purpose

An integration connects ProjectOS to an external system. Integrations are how ProjectOS interacts with the world beyond its own boundary: CI/CD systems, cloud providers, monitoring tools, identity providers, data stores, and communication platforms.

An integration is not:
- A library dependency (those are managed by the package manager).
- An internal component connection (those are governed by the data model and workflow contracts).
- A configuration file (those are managed by the configuration store).

An integration is a live connection to an external system that requires authentication, has an execution path, can fail independently, and must be health-checked.

---

## 2. Integration Contract: Required Properties

Every integration must define all of the following properties.

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `id` | string | Yes | Unique identifier. Format: `integration-{system}-{instance}`. |
| `name` | string | Yes | Human-readable name. |
| `version` | semver | Yes | Integration definition version. |
| `system` | string | Yes | The external system being integrated (e.g., `github`, `aws-s3`, `datadog`, `okta`). |
| `purpose` | string | Yes | Why this integration exists. What capability does it provide to ProjectOS? |
| `auth` | AuthSpec | Yes | Authentication configuration. See Section 3. |
| `endpoints` | array[EndpointSpec] | Yes | The specific API endpoints or connection points used. |
| `execution_path` | ExecutionSpec | Yes | How data flows between ProjectOS and the external system. See Section 4. |
| `failure_handling` | FailureSpec | Yes | How failures are detected and handled. See Section 5. |
| `health_check` | HealthCheckSpec | Yes | How the integration's health is verified. See Section 6. |
| `dependencies` | array[string] | Yes | What other integrations or components this depends on. Empty array if none. |
| `rate_limits` | RateLimitSpec | No | Known rate limits for the external system. |
| `data_classification` | string | Yes | What classification level of data flows through this integration. References `DATA_CLASSIFICATION.md`. |
| `owner` | string | Yes | Who is responsible for this integration. |

---

## 3. Authentication Requirements

### 3.1 Auth Specification

| Field | Description |
|-------|-------------|
| `method` | Authentication method: `api_key`, `oauth2`, `service_account`, `mutual_tls`, `iam_role`, `token`. |
| `credential_ref` | Reference to the credential in the secret management system. Never stored inline. |
| `rotation_policy` | How often the credential is rotated. Must align with `SECRETS_POLICY.md`. |
| `scope` | What permissions the credential grants. Must follow least-privilege. |
| `expiry_detection` | How the integration detects credential expiry (error code, pre-emptive check, scheduled rotation). |

### 3.2 Auth Rules

1. **No hardcoded credentials.** Credentials are referenced, never stored in integration definitions.
2. **Least privilege.** Integrations request only the permissions needed for their defined purpose.
3. **Rotation awareness.** Integrations must handle credential rotation without downtime.
4. **Expiry handling.** Integrations must detect and report credential expiry before it causes failures.
5. **Audit trail.** All authentication events (success, failure, rotation) are logged.

---

## 4. Execution Path

### 4.1 Execution Specification

| Field | Description |
|-------|-------------|
| `direction` | Data flow direction: `inbound` (external to ProjectOS), `outbound` (ProjectOS to external), `bidirectional`. |
| `protocol` | Communication protocol: `https`, `grpc`, `websocket`, `ssh`, `database_protocol`. |
| `data_format` | Data format: `json`, `xml`, `protobuf`, `csv`, `binary`. |
| `request_schema` | Schema for data sent to the external system. |
| `response_schema` | Schema for data received from the external system. |
| `timeout` | Maximum time to wait for a response. |
| `retry_policy` | Retry behavior on transient failure (max retries, backoff strategy). |

### 4.2 Execution Rules

1. **Schema validation on both sides.** Data sent to and received from external systems is validated against defined schemas.
2. **Timeouts are mandatory.** No integration call may block indefinitely.
3. **Retries are bounded.** Max retries and backoff strategy must be defined. No infinite retry loops.
4. **Side effects are documented.** If an integration call modifies state in the external system, this must be declared.
5. **Idempotency is declared.** Whether the integration call is safe to retry must be explicitly stated.

---

## 5. Failure Handling

### 5.1 Failure Categories

| Category | Description | Expected Response |
|----------|-------------|-------------------|
| **Transient** | Temporary failure (network timeout, rate limit, service restart). | Retry with backoff. |
| **Authentication** | Credential invalid, expired, or insufficient. | Rotate credential. Alert operator. |
| **Schema Violation** | External system returned data that does not match expected schema. | Log violation. Do not propagate invalid data. Alert operator. |
| **Rate Limited** | External system is rejecting requests due to rate limits. | Back off. Respect rate limit headers. Queue requests if supported. |
| **Permanent** | External system has changed its API, discontinued a feature, or is permanently unavailable. | Alert operator. Mark integration as degraded. |
| **Partial** | Some requests succeed, others fail. Mixed results. | Process successful results. Log and retry failures individually. |

### 5.2 Failure Rules

1. **Fail loudly.** Integration failures must be logged and alerted. Silent failures are unacceptable.
2. **Fail safely.** Integration failures must not corrupt local state. If a write to an external system fails, local state must not reflect a successful write.
3. **Degrade gracefully.** If a non-critical integration fails, the system should continue operating without it and report the degradation.
4. **Circuit breaker pattern.** After repeated failures, stop calling the external system temporarily. Periodically test recovery.

---

## 6. Health Checking

### 6.1 Health Check Specification

| Field | Description |
|-------|-------------|
| `method` | How to check health: `ping`, `api_call`, `auth_test`, `query`, `custom`. |
| `endpoint` | The specific endpoint or method used for health checking. |
| `interval` | How often to check (e.g., every 60 seconds, every 5 minutes). |
| `timeout` | How long to wait for a health check response. |
| `healthy_criteria` | What constitutes a healthy response (status code, response content, latency threshold). |
| `unhealthy_threshold` | How many consecutive failures before marking unhealthy. |
| `recovery_threshold` | How many consecutive successes before marking healthy again. |

### 6.2 Health States

| State | Description | System Behavior |
|-------|-------------|-----------------|
| **Healthy** | Health checks passing. Integration is fully operational. | Normal operation. |
| **Degraded** | Health checks intermittently failing. Integration is partially operational. | Reduced reliance. Increased monitoring. Alert operator. |
| **Unhealthy** | Health checks consistently failing. Integration is not operational. | Circuit breaker open. Skip integration calls. Alert operator. |
| **Unknown** | No health check data available (integration just started, health check misconfigured). | Treat as degraded until verified. |

---

## 7. What Does Not Count as a Real Integration

To prevent "integration theater" (claiming integrations that do not actually work), ProjectOS defines what does NOT count:

| Not an Integration | Why |
|-------------------|-----|
| A configuration field for an external URL with no code that calls it. | Configuration is not execution. |
| A library dependency that wraps an API but is never invoked in any workflow or skill. | Unused code is not integration. |
| A mock or stub that simulates an external system's responses. | Mocks are for testing, not production integration. |
| A documentation page describing how one could integrate with a system. | Plans are not implementations. |
| An API key stored in secrets with no code that uses it. | Credentials without execution are not integration. |

A real integration must have: defined auth, a working execution path, failure handling, health checking, and at least one skill or workflow that uses it.

---

## 8. How to Update This Document

1. **Adding an integration:** Submit a PR with the integration definition following the contract in Section 2.
2. **Modifying integration requirements:** Requires RFC process. Changes affect all existing integrations.
3. **Deprecating an integration:** Mark as deprecated with migration guidance. Remove after two release cycles with no active consumers.

---

## 9. Minimum Standards

- Every integration must satisfy the full integration contract (Section 2).
- Integrations must have working health checks before they are considered operational.
- Integrations must handle all failure categories defined in Section 5.
- Authentication must follow `SECRETS_POLICY.md`.
- Data flowing through integrations must respect `DATA_CLASSIFICATION.md`.
- Integrations must be declared in the wiring audit scope.
- Mock integrations are permitted only in test environments and must be clearly labeled.
