# dragon-rider-core/src/test

Test source-set root. Keep Java tests under `java` and test fixtures under `resources`; the parent Maven build separates unit tests from `*IT.java` integration tests.

Module context: Core feature-toggle API and runtime: DragonRider, feature/property/event models, stores, strategies, and authorization contracts live here. Treat changes as shared API changes and check dependent modules.

Child directories: java, resources.

