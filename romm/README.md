# RomM Stack

Game library manager with a MariaDB backend and reverse-proxy friendly networking.

## Features

- **Web UI**: central interface for browsing and managing game libraries.
- **MariaDB backend**: persistent metadata storage on an internal network.
- **Library mounts**: ROMs and BIOS are mounted from a configurable base directory.
- **Runtime secrets**: database credentials and auth secrets stay in `.env`.

## Optional OpenID Connect

Register the public RomM URL with callback path `/api/oauth/openid`. Set the issuer, client credentials and redirect URI in the private environment before enabling `OIDC_ENABLED`. Password login remains available and OIDC registration stays disabled. On RomM 5.5, matching an existing password account by email alone is insufficient. Verify the issuer and subject mapping before relying on SSO.

## Configuration

### Environment Variables

Copy the example file to `.env`, then set the database credentials and library root:

```bash
cp .env.example .env
```

Key variables:

- `ROMM_DB_NAME`
- `ROMM_DB_USER`
- `ROMM_DB_PASSWORD`
- `ROMM_DB_ROOT_PASSWORD`
- `ROMM_AUTH_SECRET_KEY`
- `LOCAL_RETROPIE_BASE`

## Services & Ports

| Service | Internal Port | Access Pattern | Notes |
| --- | --- | --- | --- |
| RomM | `8080` | `http://romm:8080` | Web UI on `npm_network`. |
| MariaDB | `3306` | internal only | Database stays on the private `romm_network`. |

## Container Images

| Service | Image |
| --- | --- |
| RomM | `rommapp/romm:5` |
| MariaDB | `mariadb:13.1.2` |

RomM follows the `5` release line. Back up its data and review upstream
release notes before redeploying. The [RomM 5.5.2 example](https://github.com/rommapp/romm/blob/5.5.2/examples/docker-compose.example.yml)
tracks MariaDB `latest`. This stack pins the release used by the
[development stack](https://github.com/rommapp/romm/blob/5.5.2/docker-compose.yml)
to keep database upgrades independent of RomM updates. Check the installed
server version before switching from a floating tag and avoid downgrading an
existing data directory. `MARIADB_AUTO_UPGRADE=1` lets the image entrypoint update
MariaDB system tables when the installed server requires it. The entrypoint
keeps its default system-database backup before an upgrade. This does not
replace backups of the application database. See the [MariaDB image documentation](https://mariadb.com/docs/server/server-management/automated-mariadb-deployment-and-administration/docker-and-mariadb/mariadb-server-docker-official-image-environment-variables).

## Usage

1. Copy `.env.example` to `.env`.
2. Set the database credentials and `LOCAL_RETROPIE_BASE`.
3. Start the stack:

   ```bash
   docker compose up -d
   ```

4. Access RomM through Nginx Proxy Manager on the host you configure for the service.

## RomM 5.3.0 migration

RomM 5.3.0 no longer detects the library layout from `filesystem.roms_folder`
and `filesystem.firmware_folder`. Those keys must be removed from
`config.yml`, otherwise the container refuses to start. This stack uses the
recommended Structure A layout (`/romm/library/roms/{platform}` and
`/romm/library/bios/{platform}`), so the config must contain:

```yaml
filesystem:
  structure:
    default: "roms/{platform}/{game}"
    firmware: "bios/{platform}"
```

Keep the existing `exclude`, `system`, `scan` and `emulatorjs` sections when
migrating; only replace the two removed filesystem keys. Back up MariaDB and
`config.yml`, redeploy the intended image version, then run a small library scan before a
full rescan. The 5.3.0 release also changes emulator-streaming configuration
to one entry per container; this stack does not enable streaming, so no
streaming migration is needed here.

This migration applies when upgrading from an older configuration, including
when moving directly to 5.4.0. The Compose file tracks major version 5.

## RomM 5.5 migration

Read the [5.5.0 migration notes](https://github.com/rommapp/romm/releases/tag/5.5.0)
even if deploying 5.5.1 or later. Back up the database, assets and config,
then allow first-start database migrations to finish without restarting RomM.
Move `emulatorjs.cache_limit` to `emulatorjs.cache.limit` if present:

```yaml
emulatorjs:
  cache:
    limit: null
```

Keep the existing limit if it differs from this example. RomM now rejects
scalar values for configuration sections that expect a mapping. Check the
release notes for integration changes if you use Tinfoil, OIDC or save sync.

## Security Notes

- Keep `ROMM_AUTH_SECRET_KEY` and database credentials in `.env`.
- The web UI is only exposed through the reverse proxy network.
- The game library and BIOS paths should point to trusted local storage.

## Additional Resources

- [RomM Documentation](https://docs.romm.app/)

## Updates

### Standard upstream updates

Before redeploying, back up MariaDB and `/romm/config/config.yml`, then review
the matching official release notes and configuration reference. After
redeploying through Portainer, verify that the container is running, its
configuration parses correctly, and a small library scan completes without
errors. RomM reads `config.yml` from `/romm/config/config.yml`.
