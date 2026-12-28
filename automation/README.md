# Automation Stack

Docker event automation, image monitoring, and automatic container updates through Telegram.

## Features

- **Docker Telegram Notifier**: sends container lifecycle events to Telegram.
- **Diun**: watches container images for updates and reports them to Telegram.
- **Watchtower**: updates running containers on a schedule and reports results to Telegram.

## Configuration

### Environment Variables

This stack requires a `.env` file for configuration. Copy the example file, then set the Telegram credentials and data root:

```bash
cp .env.example .env
```

Key variables:

- `DOCKER_DATA_BASEFOLDER`: persistent data root
- `DOCKER_CONFIG_FILE`: host Docker `config.json` used by Diun and Watchtower for
  private registry authentication. Set it to an existing file on the Docker host.
  For public images only, this can be a file containing `{}`.
- `TELEGRAM_BOT_TOKEN`: Telegram bot token
- `TELEGRAM_CHAT_ID`: Telegram chat ID

## Services & Ports

| Service | Access Pattern | Notes |
| --- | --- | --- |
| Diun | internal only | No published web UI; consumes the Docker socket. |
| Docker Telegram Notifier | internal only | No published web UI; consumes the Docker socket. |
| Watchtower | internal only | No published web UI; consumes the Docker socket. |

## Container Images

| Service | Image |
| --- | --- |
| Diun | `crazymax/diun:4` |
| Docker Telegram Notifier | `lorcas/docker-telegram-notifier:1` |
| Watchtower | `nickfedor/watchtower:1` |

## Usage

1. Copy `.env.example` to `.env`.
2. Fill in `TELEGRAM_BOT_TOKEN` and `TELEGRAM_CHAT_ID`.
3. Deploy the stack:

   ```bash
   docker compose up -d
   ```

## Automatic updates

Watchtower selects running containers matching either label below.

- `com.centurylinklabs.watchtower.enable=true` opts a service into updates.
- `io.portainer.server=true` also includes standalone Portainer servers.
  Remove this second selector to manage Portainer upgrades separately.

Use the combined label filter on its own. Enabling `WATCHTOWER_LABEL_ENABLE`
as well would require the first label on every selected container.
Check the labels on the host before deployment, including services outside
this repository. Keep a current Portainer backup and a recovery path that
works when the management UI is unavailable.

Watchtower itself follows the version 1 line. Other major tags also allow
updates within the selected series. A moving tag can still introduce schema
changes. Check the scheduled report and application health after updates,
especially for services that share a database or run as a pair.

## Security Notes

- All services mount `/var/run/docker.sock`, so deploy only in trusted networks.
- The Telegram token and chat ID must live in `.env`, not in the compose file.
- Watchtower runs on a schedule and can update containers automatically, so keep the container allowlist intentional.
- Watchtower reads `DOCKER_CONFIG_FILE` as a read-only mount so it can pull
  private GHCR images already authorized for Docker on the host.

## Additional Resources

- [Docker Security Documentation](https://docs.docker.com/engine/security/)
- [Diun Documentation](https://crazymax.dev/diun/)
- [Docker Telegram Notifier](https://github.com/luc-ass/docker-telegram-notifier)
- [Watchtower Documentation](https://watchtower.nickfedor.com/)
