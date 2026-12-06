# DRAGONRIDER repository guidance

- This is a Maven multi-module Java project. Use the root `pom.xml` for the module list and shared configuration; use each module's `pom.xml` for its own dependencies and plugins.
- The parent POM sets Java source and target compatibility to 1.8 and UTF-8 source encoding. Preserve those project settings unless the task explicitly changes them.
- Keep changes in the module that owns the affected implementation, tests, or resources. Check that module's existing code and neighboring tests before changing behavior or public APIs.
- Treat module-specific resource files and integration dependencies as authoritative; do not assume one module's backend, framework, or conventions apply to another.
- Preserve existing configuration, schema, and resource formats when editing them, and update directly related tests or consumers when behavior changes.
- Do not infer build or test commands from the presence of Maven alone; follow the plugins and test setup declared in the relevant POMs.
