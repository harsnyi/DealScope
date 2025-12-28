VPC_ID ?= vpc-02a0455f320001168
S3_BUCKET ?= deal-scope-data
WORKER_AMI ?= ami-0fa91bc90632c73c9
WORKER_TYPE ?= t3.medium
AIRFLOW_AMI ?= ami-0fa91bc90632c73c9
KEY_NAME ?= airflow-key

.PHONY: help init plan apply destroy

help:
	@echo "Available commands:"
	@echo "  make init        Initialize Terraform"
	@echo "  make plan        Show Terraform plan"
	@echo "  make apply       Apply Terraform infrastructure"
	@echo "  make destroy     Destroy Terraform infrastructure"

init:
	terraform init

plan:
	terraform plan \
		-var="vpc_id=$(VPC_ID)" \
		-var="s3_bucket=$(S3_BUCKET)" \
		-var="worker_ami=$(WORKER_AMI)" \
		-var="worker_type=$(WORKER_TYPE)" \
		-var="key_name=$(KEY_NAME)" \
		-var="airflow_ami=$(AIRFLOW_AMI)"

apply:
	terraform apply -auto-approve \
		-var="vpc_id=$(VPC_ID)" \
		-var="s3_bucket=$(S3_BUCKET)" \
		-var="worker_ami=$(WORKER_AMI)" \
		-var="worker_type=$(WORKER_TYPE)" \
		-var="key_name=$(KEY_NAME)" \
		-var="airflow_ami=$(AIRFLOW_AMI)"

destroy:
	terraform destroy -auto-approve \
		-var="vpc_id=$(VPC_ID)" \
		-var="s3_bucket=$(S3_BUCKET)" \
		-var="worker_ami=$(WORKER_AMI)" \
		-var="worker_type=$(WORKER_TYPE)" \
		-var="key_name=$(KEY_NAME)" \
		-var="airflow_ami=$(AIRFLOW_AMI)"
