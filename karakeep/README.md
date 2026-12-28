# KaraKeep Stack

Bookmarks and media organization stack with a web UI, headless browser automation, and a MeiliSearch backend.

## Features

- **Web UI**: central interface for organizing bookmarks and saved content.
- **Chrome automation**: headless Chrome for scraping and browser-driven workflows.
- **MeiliSearch**: fast and typo-tolerant search backend.
- **Persistent storage**: application data and search data live in Docker volumes.
- **Reverse-proxy friendly**: the web service joins `npm_network`.

## Optional OpenID Connect

Register `/api/auth/callback/custom` on the origin configured by `NEXTAUTH_URL`. Set the discovery URL, client ID, secret and display name in the private environment. Keep `DISABLE_SIGNUPS=true` for an existing-users-only instance. Local passwords remain enabled and implicit account linking by email is disabled. Confirm the provider subject is linked to the intended user before relying on SSO.

## Configuration

### Environment Variables

Copy the example file to `.env`, then set the auth and search secrets:

```bash
cp .env.example .env
```

Key variables:

- `KARAKEEP_VERSION`
- `NEXTAUTH_SECRET`
- `MEILI_MASTER_KEY`
- `NEXTAUTH_URL`
- `DISABLE_SIGNUPS`
- `OPENAI_API_KEY` if you enable the optional AI features

### Storage

| Path or Volume | Purpose |
| --- | --- |
| `data` | KaraKeep application data |
| `meilisearch` | MeiliSearch data |

## Services & Ports

| Service | Internal Port | Access Pattern | Notes |
| --- | --- | --- | --- |
| KaraKeep web | `3000` | `http://karakeep:3000` | Published through Nginx Proxy Manager. |
| Chrome | `9222` | internal only | Headless browser debugging endpoint. |
| MeiliSearch | `7700` | internal only | Search backend on the private app network. |

## Container Images

| Service | Image |
| --- | --- |
| KaraKeep web | `ghcr.io/karakeep-app/karakeep:${KARAKEEP_VERSION:-0.36.0}` |
| Chrome | `ghcr.io/karakeep-app/karakeep-chrome:release` |
| MeiliSearch | `getmeili/meilisearch:v1.55.0` |

Keep Meilisearch aligned with the official Compose file for the Karakeep
release. Back up the app data and the search database before changing either
version. For an existing Meilisearch database, follow its [upgrade guide](https://www.meilisearch.com/docs/resources/self_hosting/configuration/reference#dumpless-upgrade)
and remove the migration flag after confirming the upgraded database works.

## Usage

1. Copy `.env.example` to `.env`.
2. Set `NEXTAUTH_SECRET`, `MEILI_MASTER_KEY`, and `NEXTAUTH_URL`.
3. Start the stack:

   ```bash
   docker compose up -d
   ```

4. Publish the web service through Nginx Proxy Manager.

## Security Notes

- Keep auth and search secrets in `.env`.
- Do not expose the Chrome debugging port publicly.
- Keep MeiliSearch on the internal network only.

## Troubleshooting

- Check logs with `docker compose logs web`, `docker compose logs chrome`, and `docker compose logs meilisearch`.
- Verify that `NEXTAUTH_URL` matches the public URL you publish.
- Confirm that `MEILI_MASTER_KEY` is identical in the web and MeiliSearch services.

## Additional Resources

- [KaraKeep Documentation](https://docs.karakeep.app/)
- [MeiliSearch Documentation](https://docs.meilisearch.com/)
- [Alpine Chrome Documentation](https://github.com/Zenika/alpine-chrome)
- [NextAuth Documentation](https://next-auth.js.org/)
