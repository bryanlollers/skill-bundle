# Image Build Reference

Rules that hold for any language, and what to look up for the language and base image in use. Image contents, tags and tool flags differ and change, so don't write them from memory.

## Look up first

If the project has `docs/project-spec.md`, read it for the stack and where versions are defined. If it disagrees with the project's actual config, tell the user instead of picking one. If there's no spec, find the stack from the repo and ask about what it doesn't show.

Then read `docs/topics/container-images.md` if it exists. Use its answers for the points below if it matches the language version and base image. If an answer has no version, recheck it after 90 days. A current file is enough for writing or reviewing an image, so don't recheck its confirmed rules. Open their sources again only before pushing an image to production, or when a rule is unclear or doesn't fit what you see.

**Before writing or changing an image build, update the topic file:**

1. Pick the points below that this task needs.
2. For each one without a current confirmed rule in the file, open the official documentation for the language, its package manager and the base image, and find the way it recommends now.
3. Add one line per point to `docs/topics/container-images.md`: the rule with its link under "Confirmed", or "couldn't check" with the reason under "Not confirmed". The only valid reason is that the docs couldn't be opened or don't answer it. Already knowing the answer isn't one, because what you remember may describe an older version. Save only what the page says, with its exact conditions. Your own design choices aren't confirmed rules, so leave them out.

Start the image work when every point you picked has a line. Current tags and digests are the exception: look them up each time and don't save them. In a read-only task, put the lines in your report instead.

Points to pick from:

- **Base image variants:** which are official and still supported, and what the smaller ones leave out, such as a shell, a package manager, CA certificates or time zone data.
- **System library:** whether the variant uses a different C library from the build image. Native modules and prebuilt binaries may not run on it.
- **Non-root user:** whether the image has one, and its name or numeric ID.
- **Clean install:** the command that installs exactly what the lockfile says, and how to leave out dev dependencies.
- **Build output:** what the final image needs to run: a single binary, a bundle, or a runtime with installed packages.
- **Cache location:** where the package manager keeps its cache, so it can be a build cache mount instead of a layer.
- **Container limits:** whether the runtime notices the container's memory and CPU limits by itself, or needs a setting.
- **Shutdown:** whether the process handles the stop signal when it runs as PID 1.

Create the topic file if it doesn't exist (you don't have to ask first). Record the technology and version and the date checked at the top, and tell the user about anything you couldn't check.

If the file is out of date, recheck only the rules this task needs and replace each old rule with the rechecked one, so no rule appears twice. Move the rest under "Not rechecked since <old version or date>", and don't rely on them until they're checked.

Never save guesses, secrets, internal hostnames or customer data.

## Lasting rules

- **Build and run on matching bases.** Copying compiled dependencies between images with different C libraries or CPU architectures fails at run time, not at build time.
- **A tag can move.** Pin the digest as well when builds must be reproducible, and have something update it, or security fixes never arrive.
- **Deleting a file in a later layer doesn't remove it.** It's still in the image. Clean up in the same instruction, or leave it behind in a build stage.
- **Use build secret mounts for private registries.** Build arguments and environment variables can be read from the finished image or its history.
- **Use the exec form for the start command** (`CMD ["app"]`). With the shell form, the shell can receive the stop signal instead of the app, which is then killed without shutting down cleanly.
- **Use a numeric user ID** when the platform checks that the container isn't root, because it may not be able to resolve a name.
- **Smallest isn't always best.** An image without a shell is harder to debug, and an unfamiliar C library can cost more time than the space is worth.
- **Check the result, not just the Dockerfile.** Run the built image as its real user, confirm it starts and stops cleanly, and look at its size and contents.
