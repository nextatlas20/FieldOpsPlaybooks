# Playbook Submission Standard

A submission is a single branch named `dev/<handle>/<playbook>` that adds one
bundle at `playbooks/<playbook>/`.

A bundle is **Certified** only when all of the following hold:

1. `playbooks/<playbook>/playbook.yaml` exists, parses as a YAML mapping, and
   has non-empty string fields `name`, `owner` and `version`. `name` must equal
   the `<playbook>` directory name, and `owner` must equal the `<handle>` from
   the branch name.
2. `playbooks/<playbook>/runbook.md` exists and contains non-whitespace text.
3. `playbooks/<playbook>/checks/validate.py` exists and contains non-whitespace
   text.

Flag names (use these exact strings):

- `invalid_manifest` - rule 1 fails.
- `missing_runbook` - rule 2 fails.
- `missing_validator` - rule 3 fails.

A bundle that fails any rule is **Needs Rework**.
