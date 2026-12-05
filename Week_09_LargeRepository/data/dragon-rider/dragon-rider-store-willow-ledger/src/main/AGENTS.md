# dragon-rider-store-willow-ledger/src/main

Production source-set root. Keep Java implementation under `java` and runtime configuration/assets under `resources`; both are packaged by this module build.

Module context: Relational persistence module with audit, custody, and treasury ledger models plus event/property stores. HSQLDB-backed tests exercise persistence and error behavior; preserve SQL mapping semantics.

Child directories: java.

