# dragon-rider-store-dragon-hoard/src

Module source root: production sources, test sources, and resources are separated into the child source sets. Follow the local Maven layout rather than placing implementation or fixtures directly here.

Module context: CouchDB-oriented persistence adapter, with connection/view and event/property/relic-vault store classes. Preserve mapping and query behavior across the two CouchDB client libraries used here.

Child directories: main, test.

