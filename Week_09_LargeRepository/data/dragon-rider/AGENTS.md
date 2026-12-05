# Dragon Rider repository

This is the DRAGONRIDER Java feature-toggle project. The parent Maven POM defines the reactor and shared dependency/build versions; its 29 registered child JAR modules provide the core API, integration adapters, web interfaces, and reusable test utilities. There is also a `dragon-rider-store-spring-sky-charter` module directory with its own POM that is not listed in the parent reactor. The project is licensed under Apache 2.0.

## Architecture
- `dragon-rider-core` contains the feature-toggle model and runtime contracts. Other modules integrate those contracts with Spring, security, JMX, command-line, web/API, rules, JSON, cache, and persistence technologies.
- `dragon-rider-test` supplies shared test helpers. Store modules are independent adapters; consult their POMs for backend dependencies before changing an integration. `dragon-rider-webapi-gryphon-codex` builds on `dragon-rider-webapi` and `dragon-rider-utils-json`.
- The parent reactor lists 29 child modules. `dragon-rider-store-spring-sky-charter` is outside it and declares parent and DRAGONRIDER dependencies at `1.6.6-SNAPSHOT`, not the root's `1.8.3`; its standalone build requires those older artifacts to resolve.
- Most modules use Maven's `src/main/java`, `src/test/java`, and `src/main/resources` layout. Root `src/license` supplies the Apache header/license files referenced by the parent build.

## Working conventions
- Keep Java source/target at 1.8 and source encoding UTF-8, as set by the parent POM and `.java-version`. Preserve the existing `org.dragonrider` package layout and public contracts.
- Reactor modules inherit versions and plugin configuration from the parent POM. Prefer its dependency management instead of adding duplicate version declarations; inspect the standalone Spring Sky Charter POM separately.
- Tests use JUnit 4 (with Mockito and shared test helpers where declared). `mvn test` runs the reactor unit-test phase; `mvn verify` also reaches the configured `*IT.java` integration-test phase. For a focused reactor module run, use `mvn -pl <module> -am test` or `mvn -pl <module> -am verify`. Backend tests may require external services.
- The parent binds the license plugin's `update-file-header` goal to `process-sources`, so Maven lifecycle runs can rewrite source headers; inspect the configuration before running it when unrelated files must remain unchanged.
- Keep adapter-specific behavior in its module, and update the nearest tests when changing store, API, cache, or serialization contracts. Check module POMs before assuming a dependency is available.
