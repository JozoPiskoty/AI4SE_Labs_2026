# dragon-rider-store-shaman-scroll-v3/src/test

Test source-set root. Keep Java tests under `java` and test fixtures under `resources`; the parent Maven build separates unit tests from `*IT.java` integration tests.

Module context: MongoDB persistence adapter with document builders and event/feature/property mappers. Tests use an in-memory Mongo-compatible fixture; keep BSON document shape and store behavior aligned.

Child directories: java, resources.

