# VibraVid policy

VibraVid is a targeted fallback for titles unavailable through the normal
Arr/indexer path. The Compose template enables ARR polling and Sonarr/Radarr
webhooks. Configure an explicit tag whitelist in the application before deploying
it, so unrelated monitored titles cannot trigger downloads. Mount the media tree
at both `/app/Video` for manual output and `/media` for paths returned by ARR.

Version 1.4.9 reads `Conf/config.toml`; older deployments may still read
`Conf/config.json`. Verify the running version and effective configuration after
an upgrade, especially `[ARR] tags_mode = "WHITELIST"` and `active_tag_ids`.
Tag IDs belong to each Sonarr/Radarr instance. A numeric ID shared by VibraVid's
ARR filter must not accidentally select a different tag in the other application.

The template follows the official latest image and uses its built-in user (UID 1000).
Setting PUID or PGID, even to 1000, makes the stock entrypoint recursively
change ownership of /app/Video at startup. The 1.5.0 entrypoint still does this. Its appuser has GID 999. For shared
media, give UID 1000 write access and use setgid on directories that must
retain the shared group.

Create one native Webhook connection per ARR application, using its corresponding
`/api/arr/webhook/sonarr/` or `/api/arr/webhook/radarr/` endpoint. Configure a
private token in VibraVid and send it in `X-Webhook-Token`; verify the connection
with the application's test action. Enabling VibraVid's receiver alone does not
configure the sending application. Polling remains the fallback for events the
installed webhook handler does not process.

Its web UI is published only through Nginx Proxy Manager, using the same
LAN/Tailscale-or-TinyAuth policy as AW Downloader. Set `VIBRAVID_PUBLIC_HOST`
in the ignored deployment environment; Compose derives the allowed host and
CSRF trusted origin from it. There is no direct host-port binding.

Do not mount the Docker socket. The upstream one-click updater would otherwise
grant the application control over the host Docker daemon.

When using a provider for a specific title, tag that title in Sonarr or Radarr
as `provider-<site>` (for example `provider-animeunity`). Review the provider,
webhook secret, and whitelist before enabling the ARR integration. AW Downloader
remains the dedicated AnimeWorld integration; its experimental Radarr support is not
enabled, so the two tools cannot compete for the same missing movies.

## First safe test

1. Open the UI through the proxy host and confirm that TinyAuth/LAN access
   works.
2. Review configuration and run a title search only; do not start a download.
3. For the first download, use a disposable title and a dedicated temporary
   output mapping before enabling any Arr integration.
