# Task 4.4 Non-Web App

## Build
```bash
docker build -t YOUR_DOCKERHUB_USERNAME/task4-log-analyzer:v1 .
```

## Run
```bash
docker run --rm YOUR_DOCKERHUB_USERNAME/task4-log-analyzer:v1
```

## Push
```bash
docker login
docker push YOUR_DOCKERHUB_USERNAME/task4-log-analyzer:v1
```

## Pull on another Docker device
```bash
docker pull YOUR_DOCKERHUB_USERNAME/task4-log-analyzer:v1
docker run --rm YOUR_DOCKERHUB_USERNAME/task4-log-analyzer:v1
```
