# dragon-rider-citadel-watch/src/test

Test source-set root. Keep Java tests under `java` and test fixtures under `resources`; the parent Maven build separates unit tests from `*IT.java` integration tests.

Module context: JMX management integration exposing DRAGONRIDER and RelicVault MBeans, with Spring wiring and client tests. Preserve the documented ObjectName and managed-operation contract.

Child directories: java, resources.

