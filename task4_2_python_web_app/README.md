# Task 4.2 Python Web App

## Build
```bash
docker build -t YOUR_DOCKERHUB_USERNAME/task4-python-app:v1 .
```

## Run
```bash
docker run -d --name task4-python-app -p 5000:5000 YOUR_DOCKERHUB_USERNAME/task4-python-app:v1
```

## Verify
Open `http://localhost:5000`

## Push
```bash
docker login
docker push YOUR_DOCKERHUB_USERNAME/task4-python-app:v1
```

## Pull on another Docker device
```bash
docker pull YOUR_DOCKERHUB_USERNAME/task4-python-app:v1
docker run -d --name task4-python-app-copy -p 5001:5000 YOUR_DOCKERHUB_USERNAME/task4-python-app:v1
```
