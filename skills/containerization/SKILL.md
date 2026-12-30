---
name: containerization
description: "Writes small, secure, reproducible container images and local container setups. Use when writing or reviewing a Dockerfile or docker-compose file, when images are large, slow to build, or run as root, or when the user mentions Docker, containers, image size, multi-stage builds, or 'works on my machine'."
---

# Containerization

## Goal
Produce container images that are minimal, build quickly through good layer caching, run as non-root, and behave the same on every machine and environment.

## Why
Bloated or careless images slow every build and deploy, enlarge the attack surface, and hide environment drift. A well-built image is the unit of deployment, so its quality shapes reliability and security everywhere it runs.

## Container Patterns
A multi-stage build with a small runtime image and a non-root user. This example is for Node.js, so use the project's own runtime, version and build output:

```dockerfile
FROM node:22-slim AS build
WORKDIR /app
COPY package*.json ./
RUN npm ci
COPY . .
RUN npm run build && npm prune --omit=dev

FROM node:22-slim
WORKDIR /app
COPY --from=build /app/node_modules ./node_modules
COPY --from=build /app/dist ./dist
USER node
CMD ["node", "dist/server.js"]
```

- Copy dependency manifests before the source code so the dependency layer stays cached.
- Pin base image versions, and add a `.dockerignore` that excludes `.git`, `node_modules` and `.env`.
- Take the runtime version from the project, and check that its native dependencies work on the chosen base image and target architecture. Start the image, don't just build it.
- For choosing a base image, or a container that won't start, stop cleanly or run elsewhere, see [Base images and runtime behavior](references/base-images-and-runtime.md).

## Red Flags
- No `USER` instruction, so the container runs as root.
- Build tools or dev dependencies in the final image.
- `COPY . .` before installing dependencies.
- Secrets passed with `ARG` or `ENV`, or copied into the image.
