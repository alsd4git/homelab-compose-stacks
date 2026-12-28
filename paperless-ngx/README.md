# Paperless-ngx Stack

A document management system with a web interface for organizing, searching, and archiving digital documents.

## Features

- **Web UI**: document management in the browser.
- **OCR and search**: full-text indexing and OCR.
- **Import/export folders**: simple document ingestion and export.
- **Document conversion**: optional Tika and Gotenberg support.
- **Persistent storage**: data, media, consume, and export directories.

## Configuration

### Environment Variables

This stack requires a `.env` file for configuration. A complete and recommended set of variables can be found in the `.env.example` file.

**To get started:**

1. Copy the `.env.example` file to `.env`:

   ```bash
   cp .env.example .env
   ```

2. Open the `.env` file, set `DOCKER_DATA_BASEFOLDER`, and generate a stable
   `PAPERLESS_SECRET_KEY` with `python3 -c "import secrets; print(secrets.token_urlsafe(64))"`.
   Keep this key private and do not rotate it casually: it signs sessions and
   tokens.
   Behind an HTTPS reverse proxy, set `PAPERLESS_URL` to the external origin
   without a trailing slash so Paperless accepts form submissions from that URL.

## Optional OpenID Connect

Set `PAPERLESS_APPS=allauth.socialaccount.providers.openid_connect` and store
`PAPERLESS_SOCIALACCOUNT_PROVIDERS` as a single line of JSON in the private
environment. Follow the [Paperless authentication guide](https://docs.paperless-ngx.com/authentication/)
for the provider settings. Register the exact callback URL
`https://<host>/accounts/oidc/<provider_id>/login/callback/`.

Local login stays enabled and social signups are disabled. Sign in locally
and link the provider from **My Profile** before testing SSO in a new session.

## Services & Ports

| Service | Internal Port | Access Pattern | Notes |
| --- | --- | --- | --- |
| Paperless-ngx | `8000` | `http://paperless-ngx:8000` | Web UI/API on `npm_network`. |
| Valkey broker | internal only | internal only | Queue and caching backend. |
| Gotenberg | internal only | internal only | Conversion backend. |
| Tika | internal only | internal only | OCR and text extraction backend. |

> **Note:** The stack is intended to be reached through the reverse proxy on `npm_network`.

## Container Images

| Service   | Image                                        |
| --------- | -------------------------------------------- |
| Webserver | `ghcr.io/paperless-ngx/paperless-ngx:3.6.3` |
| Broker    | `docker.io/valkey/valkey:9-alpine`           |
| Gotenberg | `docker.io/gotenberg/gotenberg:8.38`         |
| Tika      | `docker.io/apache/tika:3.3.1.0`              |

## Usage

1. **Setup Environment Variables**:
   - Copy the `.env.example` to `.env`.
   - Set `DOCKER_DATA_BASEFOLDER` and a unique `PAPERLESS_SECRET_KEY` as
     described above.
2. Create the `consume` and `export` directories under
   `${DOCKER_DATA_BASEFOLDER}/paperless-ngx` with permissions for Paperless, then deploy:

   ```bash
   docker compose up -d
   ```

3. Publish the web interface through Nginx Proxy Manager using the host you assign for Paperless-ngx.
4. Import documents by placing them in the `${DOCKER_DATA_BASEFOLDER}/paperless-ngx/consume` folder.
5. Exported documents will appear in the `${DOCKER_DATA_BASEFOLDER}/paperless-ngx/export` folder.

## Security Notes

- Change the default admin credentials.
- Keep the web UI behind a reverse proxy or VPN.
- Keep Paperless-ngx updated.
- `PAPERLESS_SECRET_KEY` is mandatory from Paperless-ngx v3. Store it only in
  the untracked deployment environment (or Portainer stack environment), never
  in Git. Changing it invalidates active sessions and signed tokens.
- Monitor logs for unusual activity.

## Troubleshooting

- Check logs: `docker logs paperless-ngx`
- Port conflicts: Ensure no other services use the same ports
- Import/export issues: Verify volume permissions and free space

## Additional Resources

- [Paperless-ngx Documentation](https://docs.paperless-ngx.com/)
- [Gotenberg Documentation](https://gotenberg.dev/)
- [Tika Documentation](https://tika.apache.org/)
