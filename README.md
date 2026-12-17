# Install docker
Refer: 1_Install_.txt

# Docker architecture
![Docker Architecture Overview](<2_Docker Architecture Overview Infographic.png>)


![Docker Compose Overview](<3_Docker Compose Cheat Sheet Infographic.png>)

# Run container based on Dockerhub images
docker run python:3.12-slim /bin/sh
docker run -dit python:3.12-slim /bin/sh
docker run -dit python:3.12-slim 


docker run -d --name <container_name> <image_name>
docker container run -dit --name python-cont python:3.12-slim
docker exec -it python-cont /bin/bash

## 5 Example
cd 5_runProgram
docker build -t myapp5:v1 .
docker container run -dit --name myapp5-cont myapp5:v1
docker exec -it myapp5-cont /bin/sh

docker run -dit --name myapp6-cont myapp5:v1 /bin/sh 
docker exec -it myapp6-cont /bin/sh

docker container run -dit --name myapp7-cont myapp5:v1 /bin/sh
docker exec -it myapp7-cont /bin/sh

# The main difference between these two commands is which process runs inside the Docker container when it starts.
# This command starts the container using the default CMD and/or ENTRYPOINT defined in the Docker image.
docker container run -dit --name myapp5-cont myapp5:v1
docker run -dit --name myapp6-cont myapp5:v1 /bin/sh
# Here, /bin/sh overrides the default CMD defined in the Docker image.
# Instead of starting your Python application, it starts a shell 

# To override the ENTRYPOINT
docker run -dit --name myapp6-cont --entrypoint /bin/sh myapp5:v1


---delete all the containers of this machine
docker container rm -f $(docker container ls -a -q)
---To remove all the images
docker image rm $(docker image ls -q)


# 6 Example
cd .\6_FastAPI\
>>Without Docker
uvicorn cors_FastAPI:app --reload --port 8000
python -m http.server 5500

access  http://127.0.0.1:5500/index.html

>> With docker
docker build -t fastapi-cors2:v1 .
docker container run -dit --name fastapi2-cont -p 8000:8000  fastapi-cors2:v1
  
Check the API in your browser
http://127.0.0.1:8000/      -> {"message":"Welcome to FastAPI"}
http://127.0.0.1:8000/api/data
http://127.0.0.1:8000/docs      -> Swagger UI

In a second terminal, serve the frontend from the same folder
python -m http.server 5500

http://127.0.0.1:5500/index.html

>>Uncomment lines 7-17 in cors_FastAPI.py.
docker rm -f fastapi2-cont
docker build -t fastapi-cors2:v1 .
docker run -d --name fastapi2-cont -p 8000:8000 fastapi-cors2:v1

Refresh http://127.0.0.1:5500/index.html 

# 7 Example
docker container run -dit --name web1-cont httpd
docker exec -it web1-cont /bin/sh

docker container run -dit --name web2-cont -p 80:80 httpd
docker exec -it web2-cont /bin/sh

cd 7_web_httpd
docker build -t web3-httpd:v1 .
docker container run -dit --name web3-cont -p 7000:80  web3-httpd:v1

http://localhost:7000/index.html