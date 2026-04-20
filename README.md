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

## Testing setup

Follow this guide to set up OpenVIMO on your local PC for trying it out, or for development. For deploying online, see the Deployment guide below. You will need a computer (ideally Linux or Mac OS) with:
- [Python 3 (>= 3.6)](https://www.python.org/downloads/)
- [Node.js](https://nodejs.org/en/). Make sure that the `npm` command is available in your terminal.

1. Start a local OpenVidu server:

```bash
docker run -p 4443:4443 --rm -e OPENVIDU_SECRET=MY_SECRET openvidu/openvidu-dev:2.30.0
```

This should display a `Dashboard URL`. Open it and make sure that you can join the test OpenVIDU call.

2. Create and activate a fresh Python virtual environment using the environment manager of choice. For example, pick one of:

```
# pyenv virtualenv
pyenv virtualenv 3.12 myproject-env     
pyenv activate myenv

# conda
conda create -n myenv python=3.12
conda activate myenv

# venv
python3 -m venv .venv
source .venv/bin/activate
```

3. Clone the Covfee repository:
```
git clone https://github.com/josedvq/covfee.git
```

3. With the new environment active, from the `covfee` repo root, run:

```bash
# Edit dev/dev.env and set PROJECT_DIR=../openvimo_project
scripts/dev-setup.sh
covfee-dev run
```

Covfee should not be accessible at [localhost:5001](http://localhost:5001)



## Deploying OpenVIMO online

If you want participants to access your study over the internet, treat this as a two-part deployment:

1. Deploy **OpenVidu** first.
2. Deploy **OpenVIMO** second, and point it at that OpenVidu server.

This project no longer includes an OpenVidu container. You must deploy OpenVidu separately before starting the OpenVIMO Docker stack.

### Before you start

Make sure you have:

- a Linux server that will stay online
- a domain name or public IP address for the platform
- Docker and Docker Compose installed on the server
- permission to open the network ports [required by OpenVidu](https://docs.openvidu.io/en/stable/deployment/ce/on-premises/#1-prerequisites)

If you are working inside a university or company network, the OpenVidu ports may need to be opened by your IT team first.

### Step 1: Deploy OpenVidu first

Follow the official OpenVidu on-premise guide:

- [OpenVidu on-premise deployment instructions](https://docs.openvidu.io/en/stable/deployment/ce/on-premises/)

For a first deployment, the simplest path is:

1. Start from a fresh Linux server with Docker and Docker Compose.
2. Follow the [OpenVIDU deployment instructions](https://docs.openvidu.io/en/stable/deployment/ce/on-premises/) carefully and make sure that the OpenVIDU deployment works correctly. When it is ready, confirm that these work:

- `https://your-openvidu-domain/`
- `https://your-openvidu-domain/dashboard/`

Log in to the dashboard with:

- username: `OPENVIDUAPP`
- password: the value of `OPENVIDU_SECRET`

Do not continue until you are sure that OpenVidu is working correctly.

### Step 2: Prepare this OpenVIMO project

Clone this project folder in the machine where you want to run OpenVIMO, then set the variables in `docker/.env`.

Notes:

- `COVFEE_OPENVIDU_URL` must point to the OpenVidu server you deployed in Step 1.
- `COVFEE_OPENVIDU_SECRET` must exactly match `OPENVIDU_SECRET` from the OpenVidu server.
- `COVFEE_PROJECT_WWW_URL` must be the public URL where your `www/` files are served (if needed).
- Use strong passwords and secrets before opening the study to participants.

### Step 3: Build and start OpenVIMO

From inside `openvimo_project/`, run:

```bash
docker compose --env-file docker/.env -f docker/docker-compose.yml build
docker compose --env-file docker/.env -f docker/docker-compose.yml up -d
```

### Step 4: Check the deployment

Before running a real study:

1. Open the admin page for OpenVIMO.
2. Log in with `COVFEE_ADMIN_USERNAME` and `COVFEE_ADMIN_PASSWORD`.
3. Open the consent and instructions pages and confirm the `www/` files load.
4. Start a test session yourself.
5. Confirm that camera, microphone, and video room creation work.
6. Confirm that OpenVIMO can connect to OpenVidu without errors.

If something fails, check the logs:

```bash
docker compose --env-file docker/.env -f docker/docker-compose.yml logs -f
```

### Step 5: Stopping or updating the deployment

To stop the services:

```bash
docker compose --env-file docker/.env -f docker/docker-compose.yml down
```

If you change `docker/.env`, rebuild and restart:

```bash
docker compose --env-file docker/.env -f docker/docker-compose.yml build
docker compose --env-file docker/.env -f docker/docker-compose.yml up -d
```
