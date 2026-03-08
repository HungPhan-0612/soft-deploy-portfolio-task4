# Task 4.3 New Web App

## Build
```bash
docker build -t YOUR_DOCKERHUB_USERNAME/task4-study-tracker:v1 .
```

## Run
```bash
docker run -d --name task4-study-tracker -p 8000:8000 YOUR_DOCKERHUB_USERNAME/task4-study-tracker:v1
```

## Verify
Open `http://localhost:8000`

## Push
```bash
docker login
docker push YOUR_DOCKERHUB_USERNAME/task4-study-tracker:v1
```

## Public deployment suggestion
Deploy this Docker image to a public web service such as Render after pushing it to Docker Hub.
