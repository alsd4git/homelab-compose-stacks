# aMule Test Stack

aMule download stack with an additional amutorrent helper interface.

## Features

- **aMule**: core eD2k/Kad client for downloads.
- **amutorrent**: helper web interface for managing the aMule instance.
- **Persistent storage**: configuration and downloads live under configurable data paths.

## Configuration

### Environment Variables

Copy the example file to `.env`, then set the storage paths and passwords:

```bash
cp .env.example .env
```

Key variables:

- `DOCKER_DATA_BASEFOLDER`
- `DOCKER_MEDIA_BASEFOLDER`
- `AMULE_GUI_PWD`
- `AMULE_WEBUI_PWD`

## Services & Ports

| Service | Ports | Access Pattern | Notes |
| --- | --- | --- | --- |
| aMule | `4662`, `4665/udp`, `4672/udp` | host mapped | eD2k and Kad transport only. |
| amutorrent | `4000` | internal only | Route through Nginx Proxy Manager on `npm_network`. |

## Container Images

| Service | Image |
| --- | --- |
| aMule | `ngosang/amule:latest` |
| amutorrent | `g0t3nks/amutorrent:latest` |

## Usage

1. Copy `.env.example` to `.env`.
2. Set `AMULE_GUI_PWD` and `AMULE_WEBUI_PWD`.
3. Check that the external `npm_network` exists and Nginx Proxy Manager is attached.
4. Start the stack:

   ```bash
   docker compose up -d
   ```

5. Configure the aMule client in amutorrent with host `amule`, port `4712` and the GUI password. Both services use the default Compose network.
6. Set the proxy upstream to `http://amutorrent:4000`, enable WebSockets and
   enforce HTTPS with a local access list. Verify the UI before retiring any
   bookmarks that use the old host port.

## Security Notes

- Keep the aMule web UI (4711) and external connections (4712) off the host. Only publish the three P2P ports.
- Both containers share the completed downloads directory at `/incoming` with read and write access. Only aMule mounts the temporary download directory.
- Store passwords in `.env`, not in the compose file.

## Additional Resources

- [aMule GitHub](https://github.com/amule-project/amule)
- [amutorrent GitHub](https://github.com/g0t3nks/amutorrent)
