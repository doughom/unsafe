# Unsafe

:warning: An insecure image for testing containers. :warning:

## Endpoints

| Path       | Description           | Example                                                      |
| ---------- | --------------------- | ------------------------------------------------------------ |
| `/`        | Container info        | `curl http://localhost:8000`                                 |
| `/command` | Remote code execution | `curl --json '["sleep", "5"]' http://localhost:8000/command` |
| `/procs`   | Process list          | `curl http://localhost:8000/procs`                           |
| `/livez`   | Liveness probe        | `curl http://localhost:8000/livez`                           |
| `/readyz`  | Readiness probe       | `curl http://localhost:8000/readyz`                          |

## Environment Variables

| Variable     | Description                                        |
| ------------ | -------------------------------------------------- |
| `MAX_UPTIME` | Number of seconds before `/livez` returns HTTP 500 |

## Usage

```shell
docker run --rm --publish 8000:8000 ghcr.io/doughom/unsafe:latest
```

## Local Development

```shell
docker build --tag localhost/unsafe .
docker run --rm --publish 8000:8000 localhost/unsafe
```
