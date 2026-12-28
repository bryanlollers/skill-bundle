# Test Tools Reference

What to look up about the test tools in use, and rules that hold for any of them.

## Look up first

If the project has `docs/project-spec.md`, read it for the stack and where versions are defined. If it disagrees with the project's actual config, tell the user instead of picking one. If there's no spec, find the stack from the repo and ask about what it doesn't show.

Then read `docs/topics/testing.md` if it exists. Use its answers for the points below if it matches the versions of the test runner and the framework. A current file is enough for writing or reviewing code, so don't recheck its confirmed rules, unless one is unclear or doesn't fit what you see. For anything missing or out of date, search that version's official documentation for the test runner and the framework's testing guide:

- **Recommended approach:** what the framework's own docs suggest for unit, component and full-app tests.
- **Running a subset:** the commands for one file, one test and only changed code.
- **Isolation:** whether files run in parallel, and what they share: a process, modules, a database or environment variables.
- **Mocks:** how to replace a module or function, and whether it's restored automatically after each test.
- **Time:** how to fake clocks and timers, and what the fake doesn't cover.
- **Async code:** how to wait for a result, and what happens to an error nobody waited for.
- **Database tests:** the supported way to reset data between tests.
- **Exit code:** what the runner reports when no tests match or some are skipped.

Save what you confirm to `docs/topics/testing.md` in the project, creating it if needed (you don't have to ask first), so the next session doesn't repeat the search. Record the technology and version, the date checked, and an official docs link for each rule. List what you couldn't confirm separately, and tell the user about it.

If the file is out of date, recheck only the rules this task needs and replace each old rule with the rechecked one, so no rule appears twice. Move the rest under "Not rechecked since <old version>", and don't rely on them until they're checked.

Never save guesses, secrets, internal hostnames or customer data. If the task is read-only, such as a review, report the findings instead of writing the file.

## Lasting rules

- **Use the project's existing runner, helpers and layout.** Don't add a second test tool without asking.
- **Mock only what you don't control,** such as other services and time. Mocking your own code tests the mock.
- **Wait for a condition, never for a fixed time.**
- **Make sure async checks really run.** A promise that nobody waits for can fail after its test has already passed.
- **Each test creates its own data** and passes alone, in any order and in parallel.
- **Test against the same database engine as production.** A lighter stand-in can accept queries and data that the real one rejects.
- **Check that the new test ran.** Look for its name in the output, because a wrong file name or filter can skip it without an error.
