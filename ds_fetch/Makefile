IMAGE_NAME=ds-fetch-image
CONTAINER_NAME=ds-fetch
OUTPUT_DIR=$(HOME)/Documents/prod_scope/ds_fetch/output
CONFIG_FILE=config.yaml

STAGE_VERSION=0.0.1

.PHONY: help build run scrape upload clean

help:
	@echo "Available commands:"
	@echo "  make build     Build Docker image"
	@echo "  make run    	Run scraper container"
	@echo "  make clean     Remove image"

build:
	docker build -f config/Dockerfile -t $(IMAGE_NAME) .

build_stage:
	docker build -f config/Dockerfile -t harsnyi/$(IMAGE_NAME):$(STAGE_VERSION) .

push_stage:
	docker push harsnyi/$(IMAGE_NAME):$(STAGE_VERSION)

run:
	docker run --rm \
		--name $(CONTAINER_NAME)-scrape \
		-v $(OUTPUT_DIR):/app/output \
		$(IMAGE_NAME) \
		--config $(CONFIG_FILE)

clean:
	docker rmi $(IMAGE_NAME)
