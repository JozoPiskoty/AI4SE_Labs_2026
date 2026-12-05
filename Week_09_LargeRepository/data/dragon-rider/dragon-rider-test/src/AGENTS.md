# dragon-rider-test/src

Module source root: production sources, test sources, and resources are separated into the child source sets. Follow the local Maven layout rather than placing implementation or fixtures directly here.

Module context: Reusable test support shared by modules, including assertions, abstract store/cache test fixtures, and event-repository support. Keep helpers backend-neutral where the current abstractions allow.

Child directories: main, test.

