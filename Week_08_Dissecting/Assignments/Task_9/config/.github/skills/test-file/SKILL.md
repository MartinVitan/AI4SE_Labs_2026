---
name: test-file
description: suggest tests for a source file opened in active editor
disable-model-invocation: true
---
1. If no file is opened ask user which file to test.
2. Read the target file opened in the active editor.
3. Determine appropriate tests for the source file.
4. Suggest tests to the user regarding important behaviour, edge cases and error handling.
5. For each test specify scenario and expected outcome.
6. Sort the order of tests by importance starting with the most critical tests.
7. Do not implement the tests nor modify the source file in any way, just suggest them.
