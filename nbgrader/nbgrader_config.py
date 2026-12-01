c = get_config()  # Provided by nbgrader when it loads this file.
c.ClearSolutions.begin_solution_delimeter = "// BEGIN SOLUTION"
c.ClearSolutions.end_solution_delimeter = "// END SOLUTION"
c.ClearSolutions.code_stub = {
    "typescript": 'throw new Error("Implement CELLKIND here.");',
    "javascript": 'throw new Error("Implement CELLKIND here.");',
}
c.ClearHiddenTests.begin_test_delimeter = "// BEGIN HIDDEN TESTS"
c.ClearHiddenTests.end_test_delimeter = "// END HIDDEN TESTS"
