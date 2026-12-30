# Base Images and Runtime Behavior

For choosing or changing a base image, or for a container that builds but fails to start, stop or run on another machine.

## Choosing a base image

| Base | Fits when | Watch for |
|---|---|---|
| Full distribution | Building, or many system packages are needed | Size and number of vulnerabilities; keep it out of the final stage |
| Slim distribution | Most services | Missing system libraries, certificates or time zone data |
| Small image with a different C library | Size matters and dependencies support it | Prebuilt native packages may not load, or may have to be compiled |
| Minimal image with no shell | Self-contained binaries, or a runtime variant that includes yours | No shell or package manager, so shell-form commands and debugging inside the container don't work |

Build and run on compatible bases. A native module or binary built against one C library or processor architecture may not start on another.

## Starting and stopping

- Use the exec form of the start command (`["program", "arg"]`), so the program receives stop signals directly instead of through a shell.
- Handle the stop signal: stop taking work, finish what is in progress, and exit before the platform's time limit.
- The first process in a container has extra duties. If the program starts child processes and doesn't clean them up, use a small init process.
- Listen on all interfaces, not only localhost, or the published port won't reach the program.

## Running as non-root

- Create or choose the user explicitly, and give it only the directories it writes to.
- Mounted volumes keep their own ownership, so check that the user can write to them.
- Prefer a read-only root filesystem with a separate writable temporary directory.

## Secrets during the build

Use the builder's secret mounts for credentials such as private registry tokens. A file deleted in a later layer is still in the earlier one.

## Stack-specific considerations

Take the runtime version from the project's version file or lockfile, and the target architecture from the deployment definition.

- Does the runtime respect the container's memory and CPU limits in this version, or must they be set?
- Do any dependencies compile native code, and are prebuilt versions available for this base and architecture?
- What does the program need at run time beyond its own files: certificates, fonts, time zone data, templates?
- Does the platform use the image's own health check, or define its own?

Building the image isn't enough. Start it as the final user on the target architecture, send a request, and stop it.
