compose:
	docker compose -f ops/docker-compose.yaml down
	docker compose -f ops/docker-compose.yaml build
	docker compose -f ops/docker-compose.yaml up -d --wait