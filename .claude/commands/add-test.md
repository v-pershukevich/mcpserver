Create a unit test skeleton for the selected or described code.

$ARGUMENTS

If code is selected in the editor, write tests for that specific code. Otherwise use the argument to identify what to test.

Rules:
- Use **pytest** for Python files, **xUnit** for C# files
- Cover: happy path, boundary conditions, and invalid/error inputs
- Use descriptive names: `test_<function>_<scenario>_<expected>`
- Mock all external I/O (HTTP calls, database, file system) with `unittest.mock` or `Moq`
- Output the complete, runnable test file with all necessary imports
