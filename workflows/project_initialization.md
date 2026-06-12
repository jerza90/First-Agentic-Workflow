# Project Initialization Workflow

## Objective

Set up a WAT-style project structure so future work can be coordinated through workflows and executed through deterministic tools.

## Required Inputs

- Project operating instructions in `documentation.md`
- Existing project files

## Tools to Use

- Filesystem inspection
- Markdown documentation edits

## Steps

1. Read `documentation.md`.
2. Inspect the project root for existing files and folders.
3. Create the standard WAT directories:
   - `workflows/`
   - `tools/`
   - `tmp/`
4. Add ignore rules for secrets, local credentials, and disposable processing files.
5. Add starter documentation for workflows, tools, and environment setup.
6. Verify the resulting project layout.

## Expected Outputs

- `.gitignore`
- `.env.example`
- `README.md`
- `workflows/README.md`
- `workflows/project_initialization.md`
- `tools/README.md`
- `tmp/.gitkeep`

## Error Handling

- If a file already exists, preserve its content unless the user explicitly requests a replacement.
- If a command fails due to sandboxing, request approval and rerun only the needed read or write action.

## Verification

- Confirm the expected files and folders exist.
- Confirm secrets are excluded from version control.
