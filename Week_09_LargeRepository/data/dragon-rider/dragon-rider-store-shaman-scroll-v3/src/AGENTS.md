# dragon-rider-store-shaman-scroll-v3/src

Module source root: production sources, test sources, and resources are separated into the child source sets. Follow the local Maven layout rather than placing implementation or fixtures directly here.

Module context: MongoDB persistence adapter with document builders and event/feature/property mappers. Tests use an in-memory Mongo-compatible fixture; keep BSON document shape and store behavior aligned.

Child directories: main, test.

