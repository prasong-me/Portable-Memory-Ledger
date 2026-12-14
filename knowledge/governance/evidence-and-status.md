# Evidence and Status Governance

## Evidence classes

- **Observed:** directly returned by a tool, repository read-back, runtime probe, or test output in the current evidence record.
- **Specified:** described in an approved architecture or contract document; implementation is not implied.
- **Proposed:** design recommendation awaiting owner/controller acceptance.
- **Unverified:** no sufficient current evidence has been collected.

## Reporting rules

- Never promote specified or proposed components to observed without read-back.
- Keep evidence source, timestamp, subject identifier, version, and result together.
- Distinguish request receipt, dispatch acceptance, execution completion, and acceptance result.
- Preserve original artifacts and append corrections or superseding decisions; do not rewrite provenance.
- Treat dashboards, summaries, and indexes as projections. The underlying evidence remains the basis for verification.

## Repository versus runtime state

This knowledge tree is a PML repository artifact. It does not authorize or change IRIS Core Runtime, LoopController, Supabase, device gateways, or production deployments. Runtime changes require the relevant controller/owner authorization and independent verification.
