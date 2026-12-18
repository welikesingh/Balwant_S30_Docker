Python Dockerfile running as non-root
 
 # Delete all containers (running and stopped)
docker container rm -f $(docker container ls -a -q)



# Build the image:
docker build -t org-python:3.14-slim-v2 .

# Run the container:
docker run -d --name python-api-v2 -p 8000:8000 org-python:3.14-slim-v2
 

# Run Trivy against the local Docker image:
docker image ls

>>Windows
docker run -v /var/run/docker.sock:/var/run/docker.sock -v $HOME/Library/Caches:/root/.cache/ aquasec/trivy:0.76.2 image org-python:3.14-slim-v2


>>Ubuntu
docker run --rm aquasec/trivy:latest image --scanners vuln,secret --severity HIGH,CRITICAL  org-python:3.14-slim-v2


##  Cleanup Commands


> **Warning:** These commands delete **all** containers and images on this machine.

```bash
# Delete all containers (running and stopped)
docker container rm -f $(docker container ls -a -q)

# Remove all images
docker image rm $(docker image ls -q)