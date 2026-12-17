
docker container run -dit --name org-python-con python:3.16-rc-slim
docker run aquasec/trivy image --scanners vuln,secret --severity HIGH,CRITICAL python:3.16-rc-slim

===================================================


docker build --no-cache --progress=plain -t org-python:3.16-rc-slim-v1 .

docker container run -dit --name org-python-con org-python:3.12-v1

docker exec -it org-python-con /bin/bash


To see the output of your echo, pwd, and ls -l commands, use the --progress=plain option.
docker build --progress=plain -t org-python:3.12-v1 .



# Install Trivy : Docker Hub
# https://trivy.dev/docs/latest/getting-started/installation/


docker run -v /var/run/docker.sock:/var/run/docker.sock -v $HOME/Library/Caches:/root/.cache/ aquasec/trivy:0.76.2 image --scanners vuln,secret --severity HIGH,CRITICAL org-python:3.12-v1


docker run -v /var/run/docker.sock:/var/run/docker.sock -v $HOME/Library/Caches:/root/.cache/ aquasec/trivy:0.76.2 image --scanners vuln,secret --severity HIGH,CRITICAL org-python:3.16-rc-slim-v1

==========================================================================
>>Lets create an (ECR) Elastic container registry 
login aws
ECR
create Repository:springpetclinic  
                    or
                  ltdockerimages
              --any name is fine
   select private repository


Registry is software
repository is application


--install aws cli
https://docs.aws.amazon.com/cli/latest/userguide/getting-started-install.html
Select Linux
--to install aws cli you need unzip
sudo apt install unzip


curl "https://awscli.amazonaws.com/awscli-exe-linux-x86_64.zip" -o "awscliv2.zip"
unzip awscliv2.zip
sudo ./aws/install


aws configure
go to AWS IAM to get access key and secret key for user and provide here

execute command that you got from Repository
aws ecr get-login-password...


docker tag spc:1.0 <>.dkr.ecr.us-west-2.amazonaws.com/springpetclinic:latest
docker push <>.dkr..

verify now your registry image populated

==========================================================================