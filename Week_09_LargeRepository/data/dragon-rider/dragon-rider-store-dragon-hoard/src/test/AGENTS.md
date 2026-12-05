# dragon-rider-store-dragon-hoard/src/test

Test source-set root. Keep Java tests under `java` and test fixtures under `resources`; the parent Maven build separates unit tests from `*IT.java` integration tests.

Module context: CouchDB-oriented persistence adapter, with connection/view and event/property/relic-vault store classes. Preserve mapping and query behavior across the two CouchDB client libraries used here.

Child directories: java, resources.

