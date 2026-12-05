# dragon-rider-security-spring/src/test

Test source-set root. Keep Java tests under `java` and test fixtures under `resources`; the parent Maven build separates unit tests from `*IT.java` integration tests.

Module context: Spring Security authorization-manager adapter for core feature authorization. Keep Spring integration at this boundary and verify authorization behavior with its security tests.

Child directories: java, resources.

