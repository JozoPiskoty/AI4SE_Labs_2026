# dragon-rider-test/src/test

Test source-set root. Keep Java tests under `java` and test fixtures under `resources`; the parent Maven build separates unit tests from `*IT.java` integration tests.

Module context: Reusable test support shared by modules, including assertions, abstract store/cache test fixtures, and event-repository support. Keep helpers backend-neutral where the current abstractions allow.

Child directories: java.

