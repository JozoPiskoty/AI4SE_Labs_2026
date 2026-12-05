# dragon-rider-store-spring-sky-charter

Spring Cloud Config integration exposing DRAGONRIDER properties as an environment/property source. Preserve bootstrap/config-server wiring and the property-source contract.

This module is not listed in the root reactor. Its POM requests parent `1.6.6-SNAPSHOT` and DRAGONRIDER dependencies at that version, whereas the root parent is `1.8.3`; resolve the older artifacts before invoking `mvn -f dragon-rider-store-spring-sky-charter/pom.xml test` or `verify`. Do not assume it inherits the checked-in root POM.

Files present here: .springBeans, pom.xml.

Child directories: src.
