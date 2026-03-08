# SWE40006 Task 4 Docker Command Checklist

## 4.1 Pass
```bash
docker --version
docker login
docker run hello-world
```

## 4.2 Credit
### Python app
```bash
cd task4_2_python_web_app
docker build -t YOUR_DOCKERHUB_USERNAME/task4-python-app:v1 .
docker run -d --name task4-python-app -p 5000:5000 YOUR_DOCKERHUB_USERNAME/task4-python-app:v1
```

### Hello-world web server
```bash
cd ../task4_2_hello_web_server
docker build -t YOUR_DOCKERHUB_USERNAME/task4-hello-web:v1 .
docker run -d --name task4-hello-web -p 8080:80 YOUR_DOCKERHUB_USERNAME/task4-hello-web:v1
```

### Push images
```bash
docker push YOUR_DOCKERHUB_USERNAME/task4-python-app:v1
docker push YOUR_DOCKERHUB_USERNAME/task4-hello-web:v1
```

### Pull to another Docker device
```bash
docker pull YOUR_DOCKERHUB_USERNAME/task4-python-app:v1
docker run -d --name task4-python-app-copy -p 5001:5000 YOUR_DOCKERHUB_USERNAME/task4-python-app:v1
```

## 4.3 Distinction
```bash
cd ../task4_3_new_web_app
docker build -t YOUR_DOCKERHUB_USERNAME/task4-study-tracker:v1 .
docker run -d --name task4-study-tracker -p 8000:8000 YOUR_DOCKERHUB_USERNAME/task4-study-tracker:v1
docker push YOUR_DOCKERHUB_USERNAME/task4-study-tracker:v1
```

## 4.4 HD
```bash
cd ../task4_4_non_web_app
docker build -t YOUR_DOCKERHUB_USERNAME/task4-log-analyzer:v1 .
docker run --rm YOUR_DOCKERHUB_USERNAME/task4-log-analyzer:v1
docker push YOUR_DOCKERHUB_USERNAME/task4-log-analyzer:v1
```

## Suggested evidence screenshots
1. Docker Desktop sign-in / Docker Hub account page
2. `docker run hello-world`
3. Python app running in browser at localhost:5000
4. Hello web server running at localhost:8080
5. Docker images list (`docker images`)
6. Docker containers list (`docker ps`)
7. Docker Hub repositories after push
8. Same image pulled on another device
9. New web app at localhost:8000
10. Public live deployment URL for Task 4.3
11. Non-web app output in terminal
