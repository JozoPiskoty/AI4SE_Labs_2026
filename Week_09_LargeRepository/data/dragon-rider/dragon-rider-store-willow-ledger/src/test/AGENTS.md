# dragon-rider-store-willow-ledger/src/test

Test source-set root. Keep Java tests under `java` and test fixtures under `resources`; the parent Maven build separates unit tests from `*IT.java` integration tests.

Module context: Relational persistence module with audit, custody, and treasury ledger models plus event/property stores. HSQLDB-backed tests exercise persistence and error behavior; preserve SQL mapping semantics.

Child directories: java, resources.

