---
name: infrastructure-as-code
description: "Defines and changes cloud infrastructure as reviewed, versioned code that applies safely and repeatably. Use when creating or changing cloud resources, networks, or permissions, when infrastructure was set up by hand and drifts between environments, or when the user mentions Terraform, OpenTofu, Pulumi, CloudFormation, CDK, or Bicep."
---

# Infrastructure as Code

## Goal
Describe every environment's infrastructure in code so it can be reviewed, reproduced, and changed through a predictable plan-and-apply process.

## Why
Hand-built infrastructure drifts, can't be reviewed, and can't be rebuilt after a disaster. One unreviewed change to a network rule, permission or database can cause an outage or a breach.

## Infrastructure Techniques
- Always review the plan before applying, and treat any planned destroy or replace of a stateful resource as a stop sign. What forces a replace varies by provider version, so trust the plan over memory.
- Keep state remote, locked and backed up. Never commit state files, since they often contain secrets.
- Use the same modules for every environment, with differences only in variables.
- Pin provider and module versions, and protect databases and storage from deletion.
- Grant the least privilege needed, and never put secrets in code or variables files.
- For an unexpected replace, or to rename, move or import a resource, see [Replacing and moving resources](references/replacing-and-moving-resources.md).

Example for Terraform and AWS:

```hcl
resource "aws_db_instance" "orders" {
  # ...
  deletion_protection = true
  lifecycle { prevent_destroy = true }
}
```

## Common Rationalizations
| Rationalization | Reality |
|---|---|
| "I'll just fix it in the console." | Manual changes drift from the code and get silently undone, or break, on the next apply. |
| "The plan is long, it's probably fine." | Long plans are where the unexpected replace of a database hides. Read every destroy. |
| "Give it admin access for now." | Temporary broad permissions become permanent, and they turn any leak into a full compromise. |

## Red Flags
- A plan that destroys or replaces a database, volume or bucket.
- State files, keys or secrets committed to the repository.
- Wildcard permissions such as `"*"` for actions or resources.
- Unpinned provider or module versions.
