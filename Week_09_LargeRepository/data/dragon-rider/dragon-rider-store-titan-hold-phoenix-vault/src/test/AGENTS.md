# dragon-rider-store-titan-hold-phoenix-vault/src/test

Test source-set root. Keep Java tests under `java` and test fixtures under `resources`; the parent Maven build separates unit tests from `*IT.java` integration tests.

Module context: AWS DynamoDB persistence integration, including client and feature mapper classes; LocalStack test support is declared. Preserve DynamoDB schema/mapping compatibility.

Child directories: java, resources.

