# Immich Share

[Immich Public Proxy](https://docs.ipp.nz/installation) serves shared galleries
and visitor uploads through a dedicated HTTPS origin. Both containers run
read-only on the external `npm_network` with no published host ports.

## Configuration

1. Connect the [Immich server](../immich/README.md) and reverse proxy to
   `npm_network`. Copy `.env.example` to `.env` or set all three variables in Portainer.
2. Set `IMMICH_URL` to the internal Immich server URL and `PUBLIC_BASE_URL` to
   the public HTTPS origin without a trailing slash. Both services use the
   same public origin. Keep share keys and passwords out of Compose.
3. Validate with `docker compose --env-file .env config --quiet`. When replacing
   a template with hardcoded URLs, add all three variables before redeploying.

## Services & routing

| Path | Internal upstream | Health check |
| --- | --- | --- |
| `/upload/` | `ipp-upload:3000` | `/healthcheck` |
| `/` | `ipp:3000` | `/share/healthcheck` |

Preserve the full request path on both routes. In Nginx use
`proxy_pass http://ipp-upload:3000;` inside `location /upload/ {...}`.
Keep the Immich API private. The template runs both services. For a read-only
gallery, omit the upload route and disable uploads on the Immich share.
Review the [upload limits and proxy settings](https://docs.ipp.nz/visitor-uploads)
before accepting files. Test with an expiring share, then revoke it and
check that the link stops working after the cache expires.

## Updates

Set `IPP_VERSION` once for both images. The default tracks IPP major 4 independently of the Immich server version. Keep `alangrainger/immich-public-proxy` and
`alangrainger/immich-public-proxy-upload` on the same release. Review the
shared `CONFIG` block and test gallery access and upload permissions together.
