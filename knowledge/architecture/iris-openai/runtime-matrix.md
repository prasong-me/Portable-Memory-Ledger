# Runtime Provider Matrix

All runtime providers below are **unverified** until a real environment probe and execution read-back are recorded.

| Provider | Required identification | Verification evidence |
|---|---|---|
| Python | Interpreter implementation and exact version; dependency lock; OS/architecture; isolation mode | Version probe, controlled test execution, exit status, stdout/stderr, resource/isolation evidence |
| Java | JDK/JRE distribution and version; JVM; compiler/build tool; dependency mechanism | `java -version`, compiler/build probe, controlled test execution, exit status and logs |
| Backend server | Framework and version; server process; routes; auth; data access; deployment target | Health endpoint, route contract tests, auth tests, deployment identity, log/read-back |
| Runtime Manager | Registry schema; selection policy; dispatch interface; cancellation/timeout behavior | Registry read-back, selected-provider trace, dispatch/result correlation |

## Runtime registry fields (proposed)

- `runtime_id`
- `runtime_type` (python, java, backend)
- `runtime_version`
- `provider` and `environment_id`
- `entrypoint` or service endpoint reference (never embed secrets)
- `dependency_manifest_ref`
- `isolation_profile`
- `supported_packet_versions`
- `health_probe_ref`
- `verification_status`
- `evidence_refs[]`

Do not store credentials in this registry. Store secret references only.
