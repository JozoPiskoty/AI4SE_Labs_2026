# dragon-rider-web/src

Module source root: production sources, test sources, and resources are separated into the child source sets. Follow the local Maven layout rather than placing implementation or fixtures directly here.

Module context: Servlet/JSP web interface built around the core module, with Thymeleaf, tag libraries, static assets, and web resources. Keep Java view/controller behavior consistent with templates and resource paths.

Child directories: main, test.

