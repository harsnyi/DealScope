IMAGE_NAME=ds-upload-image
CONTAINER_NAME=ds-upload
OUTPUT_DIR=$(HOME)/Documents/prod_scope/ds_fetch/output

STAGE_VERSION=0.0.1

DATE=2025_12_28
S3_BUCKET=deal-scope-data
S3_FOLDER=raw_data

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
		-e AWS_ACCESS_KEY_ID=$$AWS_ACCESS_KEY_ID \
		-e AWS_SECRET_ACCESS_KEY=$$AWS_SECRET_ACCESS_KEY \
		-v $(OUTPUT_DIR):/app/output \
		$(IMAGE_NAME) \
		--date $(DATE) \
		--bucket $(S3_BUCKET) \
		--prefix $(S3_FOLDER) \
		--base-path /app/output \

clean:
	docker rmi $(IMAGE_NAME)