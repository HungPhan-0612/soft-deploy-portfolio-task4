# Task 4.2 Hello-World Web Server

## Build
```bash
docker build -t YOUR_DOCKERHUB_USERNAME/task4-hello-web:v1 .
```

## Run
```bash
docker run -d --name task4-hello-web -p 8080:80 YOUR_DOCKERHUB_USERNAME/task4-hello-web:v1
```

## Verify
Open `http://localhost:8080`

## Push
```bash
docker login
docker push YOUR_DOCKERHUB_USERNAME/task4-hello-web:v1
```
