# Immich Stack

A self-hosted photo and video backup solution with a modern web interface and machine learning features.

## Features

- **Web UI**: photo and video management interface.
- **Machine learning**: recognition and indexing support.
- **Database backend**: Redis and PostgreSQL backing services.
- **Persistent storage**: separate upload and database paths.

## Configuration

### Environment Variables

This stack requires a `.env` file for configuration. A complete and recommended set of variables can be found in the `.env.example` file.

**To get started:**

1. Copy the `.env.example` file to `.env`:

   ```bash
   cp .env.example .env
   ```

2. Create the runtime env-file symlink used by the Compose services:

   ```bash
   ln -s .env stack.env
   ```

   `stack.env` must stay linked to `.env`; it avoids maintaining a second copy of
   database and application secrets. Portainer deployments must receive the same
   values through the stack environment.

3. Open the `.env` file and edit the variables to match your environment.

**Key variables include:**

- `UPLOAD_LOCATION`: The absolute path on your host machine where Immich will store uploaded photos and videos.
- `DB_DATA_LOCATION`: The absolute path for storing PostgreSQL data.
- `IMMICH_VERSION`: The reviewed release tag for both server and machine learning.
  Update it deliberately via Portainer after checking the release notes.
- `DB_PASSWORD`: A secure password for the database.
- `DB_USERNAME`: The database user (defaults to `postgres`).
- `DB_DATABASE_NAME`: The name of the database (defaults to `immich`).

For this 4-core / 16 GiB host, the ML worker is intentionally conservative:
`MACHINE_LEARNING_REQUEST_THREADS`, `MACHINE_LEARNING_MODEL_INTER_OP_THREADS`,
and `MACHINE_LEARNING_MODEL_INTRA_OP_THREADS` are set to `1`. The Compose service
also has a 1.5 CPU limit, a 3 GiB memory limit, and a 4 GiB combined memory/swap
limit to reduce resource pressure during bulk indexing. Increase these values
only after observing CPU, memory, and swap pressure during an import.

## Services & Ports

| Service | Internal Port | Access Pattern | Notes |
| --- | --- | --- | --- |
| Immich Server | `2283` | `http://immich_server:2283` | Web UI/API on `npm_network`. |
| Immich Machine Learning | internal only | internal only | ML service for recognition and embedding generation. |
| Redis | internal only | internal only | Cache and queue backend. |
| PostgreSQL | internal only | internal only | Primary database. |

> **Note:** The stack is intended to be reached through the reverse proxy on `npm_network`.

## Container Images

| Service          | Image                                                            |
| ---------------- | ---------------------------------------------------------------- |
| Immich Server    | `ghcr.io/immich-app/immich-server`                               |
| Machine Learning | `ghcr.io/immich-app/immich-machine-learning`                     |
| Redis            | `docker.io/valkey/valkey:9`                                      |
| Database         | `ghcr.io/immich-app/postgres:14-vectorchord0.4.3-pgvectors0.2.0` |

## Usage

1. Configure your environment variables. Prepare the directories specified by
   `UPLOAD_LOCATION` and `DB_DATA_LOCATION` on the correct disks before deployment.
2. Deploy the stack:

   ```bash
   docker compose up -d
   ```

3. Publish the web interface through Nginx Proxy Manager using the host you assign for Immich.

## Security Notes

- Change the default admin credentials
- Only expose necessary ports to the internet
- Keep Immich updated
- Monitor logs for unusual activity

## Troubleshooting

- Check logs: `docker logs immich_server`
- Port conflicts: Ensure no other services use the same ports
- Database issues: Verify volume permissions and free space

## Additional Resources

- [Immich Documentation](https://immich.app/docs/)
- [Immich GitHub](https://github.com/immich-app/immich)
- [Docker Compose Documentation](https://docs.docker.com/compose/)

## Updates

Immich is deliberately excluded from unattended Watchtower updates. For each
release, compare the official release Compose file with this repository's
documented local patch set, set the release tag and redeploy the live
stacks through Portainer. Verify the server and machine-learning health checks,
the reported application version, and migration logs before considering the
update complete.
