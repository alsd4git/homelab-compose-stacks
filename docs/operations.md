# Updating a Portainer stack

## Capture the current deployment

1. Confirm the Docker endpoint, stack name and running image IDs. Record the
   digest behind each floating tag. A local rollback tag that does not exist
   in the registry can break image monitors. Verify a published tag against
   the original digest before using it as a rollback reference.
2. Save the deployed Compose and environment in private storage. Compare
   the stack editor, runtime environment and any `stack.env` consumed by
   services. A variable available to a running container may be absent from
   the editor and disappear on the next deployment.
3. Back up the database and application files with compatible tools.
   Include named volumes, bind mounts, configuration and keys. Verify the
   backup and test restoration separately before a migration.

## Compare the effective configuration

Copy the public template into a disposable directory with its example
environment. From that directory, run the following checks.

```sh
cp .env.example .env
cp .env.example stack.env
docker compose --env-file .env -f compose.yaml config --quiet
```

Use the stack README to prepare the private values. Check the rendered
configuration locally without sending it to CI logs or a public diff.
Compare service images, published addresses, device IDs, networks, startup
dependencies and mount sources, targets and permissions.

- Keep host-specific paths, device groups, bind addresses and origins in
  Portainer variables. Preserve separate secret files and read-only mounts.
- Preserve stricter host settings such as `bind.create_host_path: false`.
  Verify the underlying disk with `findmnt -T` before updating a stack.
  An existing directory alone does not establish that the disk is mounted.
- Keep companion databases and search engines compatible with the selected
  upstream release. Review release notes before changing a major version.

## Apply and verify

Update one stack at a time. Leave pruning and forced re-pulls disabled for
configuration-only changes. Portainer may recreate other services within
the same stack. Wait for deployment completion and compare container IDs,
image digests, restart counts and health against the baseline.

Test a read-only application endpoint and the normal proxy route. Inspect
migration logs and confirm expected records or scheduled jobs. If checks
fail, pause further updates. Restore the previous Compose and environment
with matching images and, where required, a compatible data snapshot.
Keep the failed state available for diagnosis.

## Reviewing dependency updates

The [Renovate configuration](../renovate.json) requires a Renovate installation
with access to the repository. It schedules new branches on Mondays from
04:00 to 06:59 Europe/Rome, sets no hourly or concurrent PR cap and leaves
merging to the maintainer. Approve major upgrades and the qBittorrent/qbit_manage
pair in the Dependency Dashboard only after checking compatibility.

- Check version variables in both Compose defaults and `.env.example`. Changes
  to examples do not override existing Portainer variables or private env files.
- Immich stays on the v3 server line until the v4 migration is reviewed.
  Immich Share follows the independent gallery release line.
  Confirm the matching ML or upload image exists for the host architecture
  before deploying. Review upstream database and search image requirements
  separately, including PostgreSQL changes in TimescaleDB tags.
- Keep rolling tags under image monitoring. Only the services selected in
  [Automation](../automation/README.md) receive automatic Watchtower updates.
- Before publishing a deployment change, test one stack in Portainer with a
  saved rollback configuration. Check its health and proxy route and verify
  that unrelated services kept their image IDs.
