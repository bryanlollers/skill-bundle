---
name: configuration-management
description: "Manages application settings and feature flags so behavior can change per environment without code changes or leaked secrets. Use when adding or changing settings, environment variables, or feature flags, when a missing or wrong setting breaks one environment, when removing an old flag, or when the user asks to 'make this configurable' or 'put this behind a flag'."
---

# Configuration Management

## Goal
Keep configuration separate from code, validated at startup, and consistent across environments, with feature flags that are easy to turn off and to remove.

## Why
Config scattered across code and files causes "works on my machine" bugs, and a missing or mistyped value can break production long after deploy. Flags that are never cleaned up turn into dead code and untested branches.

## Configuration Techniques
- Load config from the environment or a config service in one place, and validate it at startup. Fail fast on a missing or invalid value. Branch on a config value, never on the environment's name.
- Keep secrets in a secret manager, never in the repository. Commit an example file with every key and no real values.
- Give every flag an owner and a removal date, and delete it once it's fully rolled out.
- Make defaults safe: a missing flag should mean the old, tested behavior.
- Extend the project's existing config module, and check which source wins when a value is set in several places, and whether it is read at build time or at startup. Values built into client code are public.

Example in Python with a settings library:

```python
class Settings(BaseSettings):
    database_url: PostgresDsn
    request_timeout_s: float = 5.0
    new_checkout_enabled: bool = False

settings = Settings()  # raises at startup if DATABASE_URL is missing
```

## Common Rationalizations
| Rationalization | Reality |
|---|---|
| "I'll read the env var where I need it." | Scattered reads mean nobody knows the full config, and a typo shows up only when that code path runs. |
| "We'll remove the flag later." | Old flags stay forever, and nobody dares delete them because nobody knows who relies on them. |

## Red Flags
- Environment variables read in many places instead of one config module.
- Secrets or real credentials in committed config files.
- Feature flags with no owner, or ones left in place after full rollout.
- Code that branches on the environment name instead of on a config value.
