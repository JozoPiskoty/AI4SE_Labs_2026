# dragon-rider-store-willow-ledger/src

Module source root: production sources, test sources, and resources are separated into the child source sets. Follow the local Maven layout rather than placing implementation or fixtures directly here.

Module context: Relational persistence module with audit, custody, and treasury ledger models plus event/property stores. HSQLDB-backed tests exercise persistence and error behavior; preserve SQL mapping semantics.

Child directories: main, test.

