# Engineering Workflow Center

The public dashboard derives one planning work package per existing stage. It never writes registry state, creates an issue automatically, assigns tasks, executes agents, or deploys runtime services. It is not a job scheduler.

States: complete requires a verified stage; blocked means explicit blocked status or any unfinished transitive prerequisite; active means in-progress and prerequisites satisfied; ready means planned with no unfinished registered prerequisites. Ready is a planning signal, not authorization or actual runtime readiness. State changes continue to require reviewed evidence in the owning repository.

Each work package includes the original acceptance gate, unresolved prerequisite stages, registered components, a text draft for review and a link that pre-fills a new Issue in this public architecture repository. GitHub handles identity and explicit submission; the browser receives no write credentials. Review duplicates, scope, exact target revision and sensitive information before submitting. Public tasks must not expose private operational details.

The separate GitHub view displays the previously collected bounded public issue and PR samples for owned engineering/project repositories. Unknown is not zero. Samples are not complete counts and are not matched automatically to work packages. No issue bodies or titles are copied.

Testing: unit tests cover transitive readiness, explicit blocking, invalid completion, scoped sample sanitization and nonmutation; Chromium exercises task filtering, draft selection, generated GitHub link and sample navigation. No real issue is submitted by tests.
