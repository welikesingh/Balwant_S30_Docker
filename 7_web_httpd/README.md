
## 7. Example 7 – Apache httpd Web Server

Run httpd without a port mapping (only reachable from inside Docker):

```bash
docker container run -dit --name web1-cont httpd
docker exec -it web1-cont /bin/sh
```

Run httpd with port 80 mapped to the host:

```bash
docker container run -dit --name web2-cont -p 80:80 httpd
docker exec -it web2-cont /bin/sh
```

Build and run a custom httpd image:

```bash
cd 7_web_httpd
docker build -t web3-httpd:v1 .
docker container run -dit --name web3-cont -p 7000:80 web3-httpd:v1
```

Open: <http://localhost:7000/index.html>



## Data bases: mysql
docker run -P --name cont-mysql2 -e MYSQL_ROOT_PASSWORD=my-secret-pw -d mysql
docker container exec -it cont-mysql2 mysql -u root -p


# Delete all containers (running and stopped)
docker container rm -f $(docker container ls -a -q)

# Remove all images
docker image rm $(docker image ls -q)
