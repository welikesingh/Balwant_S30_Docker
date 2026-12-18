
docker container run -dit --name python-cont-1 python:3.14-slim-trixie
docker run aquasec/trivy image --scanners vuln,secret --severity HIGH,CRITICAL python:3.14-slim-trixie

===================================================

docker build --no-cache --progress=plain -t org-python:3.14-slim-v1 .
docker container run -dit --name org-python-con-2 org-python:3.14-slim-v1

docker exec -it org-python-con-2 /bin/bash


To see the output of your echo, pwd, and ls -l commands, use the --progress=plain option.
docker build --progress=plain -t org-python:3.14-slim-v1 .

# Install Trivy : Docker Hub
# https://trivy.dev/docs/latest/getting-started/installation/

>>Windows
docker run -v /var/run/docker.sock:/var/run/docker.sock -v $HOME/Library/Caches:/root/.cache/ aquasec/trivy:0.76.2 image --scanners vuln,secret --severity HIGH,CRITICAL org-python:3.14-slim-v1


docker run -v /var/run/docker.sock:/var/run/docker.sock -v $HOME/Library/Caches:/root/.cache/ aquasec/trivy:0.76.2 image --scanners vuln,secret --severity HIGH,CRITICAL org-python:3.14-slim-v1



>>Ubuntu
docker run --rm aquasec/trivy:latest image --scanners vuln,secret --severity HIGH,CRITICAL  org-python:3.14-slim-v1

==========================================================================
>>Lets create an (ECR) Elastic container registry 
login aws
ECR
create Repository:springpetclinic  
                    or
                  ltdockerimages
              --any name is fine
   select private repository

Registry is software/ repository is application

--need clai if we like to create registory
```
aws ecr create-repository \
    --repository-name python-multistage \
    --region us-east-1
```

# Install Cli in ubuntu VM or host machine
sudo apt update

sudo apt update && sudo apt install -y curl unzip
curl "https://awscli.amazonaws.com/awscli-exe-linux-x86_64.zip" -o "awscliv2.zip"

unzip -q awscliv2.zip
sudo ./aws/install

>>Verify and Clean Up after cli install
aws --version
rm -rf awscliv2.zip aws/

>>Configure Credentials
aws configure
go to AWS IAM to get access key and secret key for user and provide here

# Authenticate Docker with ECR(Get Image URI): execute command that you got from Repository
aws ecr get-login-password --region us-east-1 | \
docker login --username AWS --password-stdin \
497938349897.dkr.ecr.us-east-1.amazonaws.com/org-python3-14-slim-v1


# Identify your local Docker image
docker image ls

>>Tag your Docker image
docker tag org-python:3.14-slim-v1 \
497938349897.dkr.ecr.us-east-1.amazonaws.com/org-python3-14-slim-v1

>>Push the Docker image to ECR
docker push \
497938349897.dkr.ecr.us-east-1.amazonaws.com/org-python3-14-slim-v1


>>verify now your registry image populated
aws ecr list-images \
    --repository-name python-multistage \
    --region us-east-1

==========================================================================
>> Pull the image from ECR and spin container
docker pull \
497938349897.dkr.ecr.us-east-1.amazonaws.com/python-multistage

>>Run the container:
docker run -d --name myapp5-cont \
497938349897.dkr.ecr.us-east-1.amazonaws.com/python-multistage

 