---
name: dependency-management
description: "Keeps third-party dependencies current, pinned, minimal, and safe. Use when adding, upgrading, or removing a package, when lockfiles conflict or builds break after an update, when packages are outdated or unmaintained, or when the user mentions npm, pip, Maven, Cargo, Dependabot, Renovate, or a breaking major version."
---

# Dependency Management

## Goal
Maintain a dependency set that is reproducible through lockfiles, regularly updated in small steps, and free of unused, abandoned, or vulnerable packages.

## Why
Every dependency is code you ship but don't control. Letting them rot turns routine updates into risky big-bang migrations, while adding them carelessly bloats builds and widens the supply-chain attack surface.

## Dependency Techniques
- Commit the lockfile, and upgrade one major version at a time.
- Read the official release notes for every version you cross before upgrading, not after the build fails. Check the project's code and settings, including production overrides, for anything they list as removed or changed.
- Before adding a package, check its maintenance, license and size, and whether a few lines of code would do instead.
- Use the package manager the project's lockfile belongs to, and its install command that fails when the lockfile is out of date. Check that the new version supports the project's runtime version.

## Red Flags
- A lockfile missing from the repo, or regenerated wholesale in an unrelated PR.
- Several major-version upgrades in one change.
- A new dependency added for a function that's only a few lines long.
