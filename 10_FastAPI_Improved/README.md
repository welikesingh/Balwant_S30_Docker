Python Dockerfile running as non-root
 
# Build the image:
docker build -t python-multistage:v1 .

# Run the container:
docker run -d --name python-api -p 8000:8000 python-multistage:v1

# Verify
docker ps
docker logs python-api

# Build only the builder stage
docker build --target builder -t python-builder:v1 .



# Run Trivy against the local Docker image:
docker image ls

docker run -v /var/run/docker.sock:/var/run/docker.sock -v $HOME/Library/Caches:/root/.cache/ aquasec/trivy:0.76.2 image python-multistage:v1

