docker network create app-network
docker network ls


## Run PostgreSQL container
docker run -d --name postgres-db --network app-network -e POSTGRES_USER=admin -e POSTGRES_PASSWORD=admin123 -e POSTGRES_DB=mydb -v postgres_data:/var/lib/postgresql/data postgres:16



docker exec -it postgres-db psql -U admin -d mydb
--here psql	PostgreSQL command-line client



CREATE TABLE students (
    id SERIAL PRIMARY KEY,
    name VARCHAR(100),
    email VARCHAR(100),
    age INTEGER
);

INSERT INTO students (name, email, age)
VALUES
    ('Rahul', 'rahul@example.com', 25),
    ('Amit', 'amit@example.com', 28),
    ('Priya', 'priya@example.com', 24);

SELECT * FROM students;
SELECT * FROM students WHERE age > 25;
SELECT COUNT(*) FROM students;


# Build Docker image for API
Open the terminal inside the python-api directory
docker build -t python-api:v1 .

## Run FastAPI container on the same network
docker run -d --name fastapi-container --network app-network -p 8000:8000 -e DATABASE_URL="postgresql://admin:admin123@postgres-db:5432/mydb" python-api:v1

This is the key command connecting your Python application to PostgreSQL.






If you use Docker Compose, you usually don't need to manually create a network.

docker compose up -d
