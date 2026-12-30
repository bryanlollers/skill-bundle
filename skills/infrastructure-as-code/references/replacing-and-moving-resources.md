# Replacing and Moving Resources

For a plan that shows an unexpected destroy or replace, or for renaming, moving, importing or splitting resources that hold data or serve traffic.

## Why a plan wants to replace something

| Cause | What to do |
|---|---|
| The resource was renamed or moved in code | Record the move with the tool's own mechanism, so state follows the resource. The next plan should show no destroy. |
| An attribute can't be changed in place | Look for an in-place alternative. Otherwise plan it as a data migration. |
| Items are identified by list position | Use stable keys, so removing one item doesn't shift the rest. |
| Someone changed it by hand | Decide which side is right, then update the code or let the plan restore it. |
| A provider or module upgrade changed a default | Set the value explicitly, and upgrade separately from other changes. |

## Replacing something that holds data

1. Take a backup and restore it somewhere to prove it works.
2. Create the new resource beside the old one.
3. Copy the data and keep it in sync, then switch traffic.
4. Remove the old resource in a later change, once nothing uses it.

Creating the replacement before destroying the original avoids a gap in service, but it doesn't copy any data. It can also fail when names must be unique.

## Working with state

- Back up the state before moving, importing or removing entries, and make sure nobody else is applying.
- After an import or move, run a plan and expect no changes. Any difference means the code doesn't match reality yet.
- Apply the exact plan that was reviewed. A new plan made at apply time may contain something else.
- Force a lock open only after confirming that the run holding it has ended.
- Keep state small enough that one mistake can't affect everything, such as one per environment and system.

## Stack-specific considerations

Check the documentation for the pinned tool and provider versions, for the specific resource in the plan.

- Which attributes force replacement? The plan is the best evidence, because this changes between provider versions.
- Do deletion guards still work when the resource block itself is removed from the code? Some guards live in the code and disappear with it, so also use the platform's own deletion protection.
- Does the state backend lock by itself, or does locking need separate setup?
- Which changes restart the resource or cause downtime even though the plan calls them in-place updates?
