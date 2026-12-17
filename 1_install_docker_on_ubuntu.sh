# https://get.docker.com/

sudo apt update
sudo apt install -y curl ca-certificates

curl -fsSL https://get.docker.com -o install-docker.sh

sudo sh install-docker.sh

sudo systemctl enable --now docker

sudo usermod -aG docker $USER
newgrp docker

docker --version
docker compose version
docker run --rm hello-world