# Lovely Longevity Labs Strength Backend

## Preparation

### VSCode

Install VSCode with the following plugins:

* Python/Pylance
* Docker
* SQL Test
* REST Client

Create virtual environment and activate it

```
cd ./backend
python -m venv .venv
source .venv/bin/activate
```

Open Ctrl+Shift+P "Python: Select Interpreter" and add `.venv/bin/python`
Then install dependencies:

```
pip install --upgrade pip
pip install -r requirements.txt
```

### Docker

Install Colima VM and Docker CLIs

```
brew install colima
brew install docker
brew install docker-compose
```

Start Colima with 

```
colima start \
    --arch aarch64 \
    --cpu 2 \
    --memory 2 \
    --disk 10 \
    --mount $HOME/.docker/certs:/etc/docker/certs.d:z
``` 


Later when no longer needed, it can be stopped using `colima start`
Other useful commands are `colima status` and `colima stop`

### Postgres

Run postgres using (only for local installation, insecure pw!)

```
docker run -d \
  --name dev-pg \
  -e POSTGRES_USER=admin \
  -e POSTGRES_PASSWORD=admin \
  -e POSTGRES_DB=lll_strength_app \
  -p 5432:5432 \
  postgres:15-alpine
```

The status of the container can be checked with `docker ps` and when no longer
needed stopped with `docker stop dev-pg` and finally removed with `docker rm dev-pg`
