# dragon-rider-test/src/main

Production source-set root. Keep Java implementation under `java` and runtime configuration/assets under `resources`; both are packaged by this module build.

Module context: Reusable test support shared by modules, including assertions, abstract store/cache test fixtures, and event-repository support. Keep helpers backend-neutral where the current abstractions allow.

Child directories: java, resources.

