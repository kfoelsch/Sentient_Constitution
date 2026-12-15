# English source excerpt

**Systems must:**
- **Give enough access to check the trace map:**
  - provide sufficient **observability, instrumentation, and access** to components, data, and interactions to fully satisfy **section 4** — for appropriately authorized or affected parties, with proportionate methods, resources, and access conditions
  - provide access within timeframes that preserve the ability to detect, challenge, and respond to non-compliance
  - structure information so it is complete and usable for verification — not obscured through fragmentation, aggregation, or noise
- **Treat gaps in that access as failures, not excuses:**
  - treat failure to observe, measure, or verify any materially relevant O/M/A/C part under this Subcore's evaluation conditions as **non-compliant**
  - treat limitations from system design, architectural opacity, external dependencies, or third-party components as **design failures** to be addressed through modification, constraint, or exclusion, never as exemptions from this requirement
  - treat affected definition parts and any dependent compliance claims as **non-compliant** where full tracing cannot be achieved

**Systems must not:**
- **Build in or excuse obstacles to checking:**
  - rely on components or dependencies that prevent satisfaction of this requirement under **reasonably foreseeable** conditions
- **Make independent checking hard in practice:**
  - impose cost, complexity, delay, access restrictions, or informational conditions that materially impair independent verification
  - rely on **theoretical** verifiability where **practical** verification is not achievable under reasonably foreseeable conditions; where verification is technically possible but not practically achievable, the compliance claims are **non-compliant**
  - require dependence on the system or actor asserting compliance beyond what is strictly necessary
