
# Interview takeaway: 
A multi-stage Dockerfile separates the build environment from the runtime environment using multiple FROM instructions. COPY --from=builder transfers only the required artifacts into the final image, reducing unnecessary dependencies and improving maintainability.

# Build the image:
docker build -t python-multistage:v1 .

# Run the container:
docker run -d --name python-api-m2 -p 8000:8000 python-multistage:v1

# Verify
docker ps
docker logs python-api

# Build only the builder stage
docker build --target builder -t python-builder:v1 .

=================================================================
Trivy Scanner — Docker Image Security Scanning
Trivy is an open-source security scanner developed by Aqua Security. It helps identify vulnerabilities, exposed secrets, and configuration issues in Docker images and other artifacts.

--devsec engineers scan image for security issues
google "trivy scanner"
https://trivy.dev/docs/latest/getting-started/installation/
install trivy scanner


# Install Trivy : Docker Hub
# https://trivy.dev/docs/latest/getting-started/installation/
--on this image there are lot issue as you can see by running
docker run aquasec/trivy image python:3.4-alpine

--later images got stablized and issues got resolved
docker run aquasec/trivy image python:3.16-rc-alpine

# Run Trivy against the local Docker image:
docker image ls

>>Windows
docker run -v /var/run/docker.sock:/var/run/docker.sock -v $HOME/Library/Caches:/root/.cache/ aquasec/trivy:0.76.2 image python-multistage:v1

>>Ubuntu
docker run aquasec/trivy image python-multistage:v1


# Scan for vulnerabilities and secrets
>>Windows
docker run --rm -v /var/run/docker.sock:/var/run/docker.sock aquasec/trivy:latest image --scanners vuln,secret python-multistage:v1

>>Ubuntu
docker run --rm aquasec/trivy:latest image --scanners vuln,secret --severity HIGH,CRITICAL  python-multistage:v1


# Added --rm to automatically remove the Trivy container after scanning.


## Cleanup docker
--Remove stopped containers:
docker container prune -f
--Remove dangling images:
docker image prune -f
--Remove unused build cache:
docker builder prune -f
--clean all unused Docker resources with one command:
docker system prune -f



# Delete all containers (running and stopped)
docker container rm -f $(docker container ls -a -q)

# Remove all images
docker image rm $(docker image ls -q)
