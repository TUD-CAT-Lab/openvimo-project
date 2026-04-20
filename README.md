# OpenVIMO Starter Project

This repository is a minimal OpenVIMO study. It mirrors `covfee_project`, but `app.py` already contains the tutorial meeting-room and dyadic videocall designs together with the `www/` assets they reference. Development is configured from `covfee/dev/dev.env` and deployment is configured from `docker/.env`.

## Project layout

```text
openvimo_project
├── app.py
├── www/
│   ├── consent.md
│   └── instructions.md
└── docker/
    ├── .env
    ├── Dockerfile
    ├── Dockerfile.local
    ├── docker-compose.yml
    ├── docker-compose.local.yml
    └── nginx.conf
```

## Development

Development is managed from the main `covfee` repository.

1. Start a local OpenVidu server:

```bash
docker run -p 4443:4443 --rm -e OPENVIDU_SECRET=MY_SECRET openvidu/openvidu-dev:2.30.0
```

2. From the `covfee` repo root, run:

```bash
# Edit dev/dev.env and set PROJECT_DIR=../openvimo_project
scripts/dev-setup.sh
covfee-dev run
```

The development environment starts webpack, the Flask backend, the Node Redux store service, and a standalone file server for `www/`.

## Environment files

- `covfee/dev/dev.env`: shared development settings used by `covfee-dev run`
- `docker/.env`: Docker Compose interpolation and runtime overrides

Important variables:

- `COVFEE_HOST`: public backend hostname used in generated URLs
- `COVFEE_PORT`: public backend port used in generated URLs
- `COVFEE_PROJECT_WWW_URL`: public URL of the standalone `www` fileserver
- `COVFEE_REDUX_STORE_HOST`: hostname of the Node Redux store service
- `COVFEE_REDUX_STORE_PORT`: port of the Node Redux store service
- `COVFEE_DATABASE_PATH`: internal database path inside the deploy image/container
- `COVFEE_OPENVIDU_URL`: URL of the OpenVidu server used by OpenVIMO
- `COVFEE_OPENVIDU_SECRET`: secret used by Covfee/OpenVIMO when requesting sessions and tokens

## Docker deployment

The default deploy image uses `docker/Dockerfile`, which clones `covfee` from GitHub at build time.

For the default Docker-based workflow:

```bash
docker compose --env-file docker/.env -f docker/docker-compose.yml build
docker compose --env-file docker/.env -f docker/docker-compose.yml up
```

To stop all services:

```bash
docker compose --env-file docker/.env -f docker/docker-compose.yml down
```

This starts:

1. `openvidu`
2. `covfee`
3. `store` from `covfee/store`
4. `www`

By default the services are exposed at:

- Covfee admin: `http://localhost:5002/admin#`
- Fileserver: `http://localhost:8002/`
- OpenVidu dashboard: `https://localhost:4443/`

The backend image clones the remote `covfee` repository into `/opt/covfee`, installs it in editable mode, installs the Node dependencies for `covfee/shared`, `covfee/client`, and `store`, then copies this project into `/opt/covfee-project` and runs `covfee make . --deploy --no-launch` during the image build using variables forwarded from `docker/.env`. At runtime the same `docker/.env` file is injected into the containers, and only the `www/` folder is mounted from the host.

### Building with a local `covfee` checkout

For local testing, `docker/Dockerfile.local` copies the sibling `covfee/` directory from the monorepo instead of cloning from GitHub. `docker/docker-compose.local.yml` overrides the default build config so `covfee` and `store` both build from that local checkout while `openvidu` and `www` keep using the same service definitions.

Run these commands from inside `openvimo_project/`:

```bash
docker compose \
  --env-file docker/.env \
  -f docker/docker-compose.yml \
  -f docker/docker-compose.local.yml \
  build
```

Start all services:

```bash
docker compose \
  --env-file docker/.env \
  -f docker/docker-compose.yml \
  -f docker/docker-compose.local.yml \
  up
```

Stop all services:

```bash
docker compose \
  --env-file docker/.env \
  -f docker/docker-compose.yml \
  -f docker/docker-compose.local.yml \
  down
```

The local override changes the Docker build context to the monorepo root, so this layout expects `openvimo_project/` and `covfee/` to be sibling directories. Docker will send everything under that root unless a top-level `.dockerignore` is added.

## Production notes

For production, deploy OpenVidu separately using the official on-premise instructions. Then point `COVFEE_OPENVIDU_URL` and `COVFEE_OPENVIDU_SECRET` at that installation, rebuild the image, and deploy the `covfee`, `store`, and `www` services without the bundled `openvidu` development container.
