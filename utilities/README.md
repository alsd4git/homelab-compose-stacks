# Utilities Stack

File management, document processing, and utility services for your homelab.

## Features

- **ConvertX**: file conversion with batch support and cleanup.
- **CUP**: Docker container update puller and notifier.
- **FileBrowser Quantum**: web-based file management.
- **Telegram Files**: Telegram-backed file management.
- **UpSnap**: host-network device discovery and Wake-on-LAN.

## Configuration

### Environment Variables

Copy the example file to `.env`, then set the persistent storage paths and optional credentials:

```bash
cp .env.example .env
```

Key variables:

- `DOCKER_DATA_BASEFOLDER`
- `DOCKER_MEDIA_BASEFOLDER`
- `TELEGRAM_API_ID`
- `TELEGRAM_API_HASH`
- `TELEGRAM_FILES_ORIGIN` — exact HTTPS origin of the upstream Telegram Files
  UI, including the scheme and any non-default port, without a trailing slash.
  Use the upstream hostname, not the watcher's. Cookies require HTTPS.
- `FILEBROWSER_ADMIN_PASSWORD`
- `CUP_GHCR_TOKEN` — GitHub token with package-read access, required when CUP
  monitors private GHCR images.

Before redeploying Telegram Files, set `TELEGRAM_FILES_ORIGIN` and ensure UID/GID
`1000:1000` can write to both the `tg-files` data bind and the Telegram media bind.

## Services & Ports

| Service | Internal Port | Access Pattern | Notes |
| --- | --- | --- | --- |
| ConvertX | `3000` | `http://convertx:3000` | Reverse-proxy friendly web UI. |
| CUP | `8000` | `http://cup:8000` | Reverse-proxy friendly web UI. |
| FileBrowser Quantum | `80` | `http://filebrowser-quantum:80` | Reverse-proxy friendly web UI. |
| Telegram Files | `80` | `http://telegram-files:80` | Reverse-proxy friendly web UI. |
| UpSnap | `5001` | `http://<host-ip>:5001` | Host-network service. |

> The services on `npm_network` are intended to be reached through Nginx Proxy Manager. Only the host-network service keeps a direct host endpoint.

## Container Images

| Service | Image |
| --- | --- |
| ConvertX | `ghcr.io/c4illin/convertx` |
| CUP | `ghcr.io/sergi0g/cup:latest` |
| FileBrowser Quantum | `ghcr.io/gtsteffaniak/filebrowser:2-stable` |
| Telegram Files | `ghcr.io/jarvis2f/telegram-files:latest` |
| UpSnap | `ghcr.io/seriousm4x/upsnap:latest` |

## Usage

1. Copy `.env.example` to `.env`.
2. Set the required environment variables.
3. Verify that `${DOCKER_DATA_BASEFOLDER}/test` exists on the intended disk
   and is accessible to UID/GID 1000. FileBrowser mounts this directory as
   `/srv`. Deleting it while the container is running breaks the next update.
4. Start the stack:

   ```bash
   docker compose up -d
   ```

## Security Notes

- `cup` mounts `/var/run/docker.sock`, so keep the stack on a trusted network.
- CUP uses `cup/cup.json` from this repo as the non-secret template; sync it to
  `${DOCKER_DATA_BASEFOLDER}/cup/cup.json` before deploying. `cup-config`
  creates the runtime-only configuration in a Docker volume using
  `CUP_GHCR_TOKEN`, so never add the token to `cup.json` or Git.
- `upsnap` uses `network_mode: host`, which exposes it directly on the host interface.
- Keep the Telegram credentials and admin password in `.env`.
- Telegram Files runs Java and nginx as `1000:1000`. Keep
  `${DOCKER_DATA_BASEFOLDER}/tg-files` private (mode `0700`): it holds the
  database and account sessions. Manual downloads use the TDLib cache under
  `tg-files/account/`, not the separate `/media` mount. The cache is not a
  permanent archive. Do not share the whole account directory.
- FileBrowser Quantum uses the inline `filebrowser_config` Compose config at
  `/home/filebrowser/config.yaml`. Its database stays in the persistent data
  mount. Back up that database before migrating an older installation.
  The template gives new users view-only source permissions and disables
  admin, API and sharing privileges by default; review existing users separately.
  `http.trustProxyHeaders` assumes access through a trusted reverse proxy.

## Nginx Proxy Manager Notes

- Use the shared upload-heavy advanced block from [`docs/nginx-proxy-manager.md`](../docs/nginx-proxy-manager.md) for `FileBrowser Quantum` and `ConvertX`.
- `Telegram Files` does not need that block because it writes to disk directly and is not upload-heavy through the web UI.

## Additional Resources

- [ConvertX Documentation](https://github.com/c4illin/convertx)
- [CUP Documentation](https://github.com/sergi0g/cup)
- [FileBrowser Quantum Documentation](https://filebrowserquantum.com/)
- [Telegram Files Documentation](https://github.com/jarvis2f/telegram-files)
- [UpSnap Documentation](https://github.com/seriousm4x/upsnap)
