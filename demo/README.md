# PipeWatch Demo

This demo app contains intentional bugs and failing tests to demonstrate PipeWatch capabilities.

## Intentional Issues:

1. **test_divide_by_zero** - Division by zero error
2. **test_multiply** - Logic bug in multiply function (returns addition instead)
3. **lint:check** - Code quality issues

## How to Test PipeWatch:

1. Push changes to trigger the pipeline
2. Wait for pipeline to fail
3. Open GitLab Duo Chat
4. Select "PipeWatch" agent
5. Ask: "Analyze the failed pipeline"
6. PipeWatch will identify failures and suggest fixes
