# Media Stack

A comprehensive media management and automation stack for your homelab environment. This stack includes tools for media organization, downloading, and streaming.

## Features

### Media Management

- **Sonarr**: TV show management and automation
- **Radarr**: Movie management and automation
- **Prowlarr**: Indexer management for Sonarr and Radarr
- **Seerr**: Media request management
- **Jellyfin**: Media streaming server
- **Cinerr**: Media browser for library discovery
- **Medialyze**: Media browser for library discovery

### Download Management

- **qBittorrent**: Torrent client with Vuetorrent UI
- **qbit_manage**: qBittorrent maintenance and tagging automation
- **Byparr**: Cloudflare bypass solution
- **AW Downloader**: Automated anime downloading and management
- **VibraVid**: Automated provider-targeted fallback for unavailable titles, using ARR polling and webhooks with tag whitelists
- **Recyclarr**: Daily Sonarr/Radarr quality-policy synchronization
- **Houndarr**: Rate-limited missing and cutoff-unmet search scheduler
- **Homepage**: Optional host-specific dashboard for media services, calendars, and download status

## Configuration

### Environment Variables

This stack requires a `.env` file for configuration. A complete and recommended set of variables can be found in the `.env.example` file.

**To get started:**

1. Copy the `.env.example` file to `.env`:

   ```bash
   cp .env.example .env
   ```

2. Open the `.env` file and edit the variables to match your environment.

**Key variables include:**

- `DOCKER_DATA_BASEFOLDER`: The absolute path for storing persistent data.
- `DOCKER_MEDIA_BASEFOLDER`: The absolute path for your media files.
- Set `JELLYFIN_RENDER_GID` to the numeric group ID reported by `stat -c '%g' /dev/dri/renderD128` on the Docker host.
- Set `RECYCLARR_API_KEY` to a private API key. Preserve the existing key when upgrading.
- `QBITTORRENT_USERNAME`: qBittorrent Web UI username used by `qbit_manage`
- `QBITTORRENT_PASSWORD`: qBittorrent Web UI password used by `qbit_manage`
- `AW_APP_KEY`: Application key used by AW Downloader.
- `SONARR_API_KEY`: API key used by VibraVid's Sonarr integration.
- `RADARR_API_KEY`: API key used by VibraVid's Radarr integration.
- `VIBRAVID_DJANGO_SECRET_KEY`: Long random secret used by VibraVid.

## Services & Ports

| Service           | Internal Port | Access Pattern              | Description                                   |
| ----------------- | ------------- | --------------------------- | --------------------------------------------- |
| **Sonarr**        | `8989`        | `http://sonarr:8989`        | TV show management.                           |
| **Radarr**        | `7878`        | `http://radarr:7878`        | Movie management.                             |
| **Prowlarr**      | `9696`        | `http://prowlarr:9696`      | Indexer management.                           |
| **qBittorrent**   | `6881`, `6881/udp` | `http://qbittorrent:8003` | Torrent client and web UI; torrent ports are mapped on host. |
| **qbit_manage**   | `8181`             | `http://qbit-manage:8181` | qBittorrent housekeeping, tagging, recheck automation, and internal Web UI/API. |
| **Jellyfin**      | `8096`        | `http://jellyfin:8096`      | Media streaming.                              |
| **Seerr**         | `5055`        | `http://seerr:5055`         | Media requests.                               |
| **Cinerr**        | `8080`        | `http://cinerr:8080`        | Media library browser.                        |
| **Medialyze**     | `8080`        | `http://medialyze:8080`     | Media library browser.                        |
| **Byparr**        | `8191`        | `http://byparr:8191`        | Cloudflare bypass.                            |
| **AW Downloader** | `6547`        | `http://aw-downloader:6547` | Anime downloading and management backend.     |
| **VibraVid**      | `8000`        | `http://vibravid:8000`      | Automated provider fallback; ARR polling and Sonarr/Radarr webhooks use tag whitelists. |
| **Recyclarr**     | —             | —                           | Runs the shared Arr policy daily at 04:17 Europe/Rome. |
| **Houndarr**      | `8877`        | `http://houndarr:8877`      | Schedules conservative Arr searches; configure it through its UI. |
| **Homepage**      | `3000`        | `http://homepage:3000`     | Optional dashboard supplied by host-specific configuration or the monitoring stack. |

> **Note:** Most services are meant to be reached through `npm_network`; qBittorrent also publishes its torrent ports on the host for peer connectivity.

> **Jellyfin note:** the media mount is writable so Jellyfin can store metadata sidecars and library state when needed. Configure metadata options to write NFO files for Film, Serie TV, and Anime. Keep automatic subtitle downloads enabled for Film and Serie TV and disabled for Anime to avoid duplicate subtitles on hardsub releases.

> **qbit_manage note:** create `${DOCKER_DATA_BASEFOLDER}/qbit-manage/config.yml` from `qbit-manage/config.yml.example`, keep the qBittorrent credentials in the stack env, and leave cleanup/cat-moves disabled unless you are ready to automate deletions. Scheduled runs assign tracker tags and apply non-destructive limits: ShareIsland 7 days and ItaTorrents 8 days with a 1,000 Kbit/s (125 KiB/s) aggregate upload cap per tracker, and the `Public` catch-all 24 hours with a 100 Kbit/s (about 13 KiB/s) aggregate cap. Rechecks remain manual. The private groups retain a torrent when the tracker reports no other seed; otherwise qBittorrent pauses it at its limit, while files and the torrent entry remain intact. Add an explicit tracker rule before using any additional private tracker. The category map should mirror the real qBittorrent folder layout, e.g. `/downloads/Radarr/` and `/downloads/Sonarr/`.

> **qBittorrent preferences note:** the reviewed non-secret desired state lives in [`qbittorrent/qBittorrent.conf.example`](qbittorrent/qBittorrent.conf.example). It is a reference applied through the Web UI/API, not a replacement for the private runtime configuration.

Before upgrading qBittorrent, check the supported version range reported in
the qbit_manage startup logs. Keep the version check enabled.

qbit_manage 5 requires a separate Web UI login. On first start, read the generated
password from `qbm_initial_password.txt` in the private qbit_manage config directory.
Use `/api/health` for anonymous health checks. Other API requests require authentication.
See the [upgrade guide](https://github.com/StuffAnThings/qbit_manage/wiki/Security#upgrading-to-50).

> **AW Downloader notifications note:** configure Telegram through the AW Downloader UI's Notifications page using its Apprise destination. Enable both `Download Completato` and `Download Fallito`; the destination URL contains the bot credentials and is stored only in AW Downloader's private runtime database.

> **Byparr note:** The stack follows `latest`, as deployed in Portainer. The compose file sets resource limits and disables the image healthcheck because `/health` starts a browser workload. `/docs` is a lightweight readiness probe. Check challenge solving separately after image updates.

> **Web UI note:** every service with an internal web UI should be exposed on `npm_network` for Nginx Proxy Manager and added to Homepage for quick access; keep direct host exposure reserved for protocols that actually need it.

> **VibraVid automation note:** configure the intended ARR tag whitelists before
> enabling polling and adding Sonarr/Radarr webhooks. These private application
> settings are not supplied by the Compose template. VibraVid uses its built-in user (UID 1000).
> Set media ownership accordingly. Setting either PUID or PGID makes the stock
> entrypoint recursively change ownership of /app/Video at startup.

> **Homepage note:** the common media compose template does not deploy Homepage. Use
> the global dashboard in the monitoring stack; a host-specific media stack can add Homepage
> when a separate dashboard is useful. Private configuration lives under the ignored
> `media/fleet/<host>/homepage/` directory. The local Docker server entry in `docker.yaml`
> points to `homepage-socket-proxy:2375`; Homepage does not mount the Docker socket directly.
> Keep API keys, qBittorrent credentials, and any login password in the private stack
> environment or ignored `.env` files. Use `{{HOMEPAGE_VAR_*}}` references in per-host YAML.

> **Network note:** shared bridge networks are consumed with `external: true` only. In this repository `npm_network` is a pre-created shared network referenced by every stack, while `pihole_network` is created by the Pi-hole stack and consumed by `media` for DNS attribution.

> **Pi-hole attribution note:** if you want Pi-hole to log queries per container, point that container's `dns` entry at the Pi-hole IP on `pihole_network` instead of using a container name. For the current stack this is `10.250.250.10`, and `Prowlarr` now joins `pihole_network` as the first test case so that resolver can actually be reached from inside the container. Docker still resolves through its embedded DNS, but the upstream resolver is the fixed Pi-hole IP.

> **NPM extra-config note:** when a service needs LAN/Tailscale access or TinyAuth gating, keep the snippet in `media/NPM-extraconf.conf` and follow the shared policy in [`docs/nginx-proxy-manager.md`](../docs/nginx-proxy-manager.md).

## Container Images

| Service          | Image                                        |
| ---------------- | -------------------------------------------- |
| AW Downloader    | `ghcr.io/savvymeat/aw-downloader:dev`        |
| VibraVid         | `ghcr.io/astraelabs/vibravid:latest`         |
| Recyclarr        | `ghcr.io/recyclarr/recyclarr:9.2.0`          |
| Houndarr         | `ghcr.io/av1155/houndarr:latest`             |
| Homepage         | `ghcr.io/gethomepage/homepage:latest`        |
| Cinerr           | `alexkouzel/cinerr:latest`                   |
| Medialyze        | `ghcr.io/frederikemmer/medialyze:latest`     |
| Byparr           | `ghcr.io/thephaseless/byparr:latest`         |
| Jellyfin         | `linuxserver/jellyfin:latest`                |
| Seerr            | `ghcr.io/seerr-team/seerr:latest`             |
| Prowlarr         | `linuxserver/prowlarr:latest`                |
| qBittorrent      | `linuxserver/qbittorrent:5.3.1`               |
| qbit_manage      | `ghcr.io/stuffanthings/qbit_manage:v5.0.0`    |
| Radarr           | `linuxserver/radarr:latest`                  |
| Sonarr           | `linuxserver/sonarr:latest`                  |

## Usage

1. **Initial Setup**:

   ```bash
   # Create required directories
   mkdir -p ${DOCKER_DATA_BASEFOLDER}/{sonarr,radarr,prowlarr,jellyfin,jellyseerr,qbittorrent/config/qBittorrent,qbit-manage,aw-downloader,cinerr,medialyze,recyclarr,vibravid}
   mkdir -p ${DOCKER_MEDIA_BASEFOLDER}/{tvseries,anime,movies,downloads}
   ```

2. **Start the Stack**:

   ```bash
   docker compose up -d
   ```

3. **Access Services**:
   - Access services through Nginx Proxy Manager or directly via their container DNS names on `npm_network`.

## Security Notes

1. **API Keys**: Keep your Sonarr API key secure and don't share it
2. **TMDB**: `TMDB_API_KEY` is optional and used only by VibraVid to try Italian localized titles before ARR searches. Keep the V3 key in the ignored local `.env` or Portainer stack environment; do not commit it.
3. **Port Exposure**: Only expose necessary ports to the internet
4. **Authentication**: Enable authentication on all services
5. **Updates**: Keep all services updated to the latest versions

## Troubleshooting

1. **Service Not Starting**:
   - Check logs: `docker compose logs <service_name>`
   - Verify environment variables
   - Check port conflicts

2. **Download Issues**:
   - Verify qBittorrent configuration
   - Check Byparr status
   - Verify indexer status in Prowlarr

3. **Media Not Showing**:
   - Check file permissions
   - Verify media paths
   - Check Sonarr/Radarr configuration

## Additional Resources

- [Sonarr Documentation](https://wiki.servarr.com/sonarr)
- [Radarr Documentation](https://wiki.servarr.com/radarr)
- [Prowlarr Documentation](https://wiki.servarr.com/prowlarr)
- [Jellyfin Documentation](https://jellyfin.org/docs)
- [qBittorrent Documentation](https://github.com/qbittorrent/qBittorrent/wiki)
- [qbit_manage Wiki](https://github.com/StuffAnThings/qbit_manage/wiki)
- [Byparr Documentation](https://github.com/ThePhaseless/Byparr)
- [Seerr Documentation](https://github.com/seerr-team/seerr)
- [AW Downloader Documentation](https://github.com/savvymeat/aw-downloader)
- [VibraVid Documentation](https://github.com/AstraeLabs/VibraVid)
- [Recyclarr Documentation](https://recyclarr.dev/)
