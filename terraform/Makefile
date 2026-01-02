VPC_ID              ?= vpc-02a0455f320001168
PRIVATE_SUBNET_ID   ?= subnet-0464ca03f4f977cdb
S3_BUCKET           ?= deal-scope-data
AIRFLOW_AMI         ?= ami-0fa91bc90632c73c9
POSTGRES_AMI        ?= ami-0fa91bc90632c73c9
KEY_NAME            ?= airflow-key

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
		-var="private_subnet_id=$(PRIVATE_SUBNET_ID)" \
		-var="s3_bucket=$(S3_BUCKET)" \
		-var="key_name=$(KEY_NAME)" \
		-var="airflow_ami=$(AIRFLOW_AMI)" \
		-var="postgres_ami=$(POSTGRES_AMI)"

apply:
	terraform apply -auto-approve \
		-var="vpc_id=$(VPC_ID)" \
		-var="private_subnet_id=$(PRIVATE_SUBNET_ID)" \
		-var="s3_bucket=$(S3_BUCKET)" \
		-var="key_name=$(KEY_NAME)" \
		-var="airflow_ami=$(AIRFLOW_AMI)" \
		-var="postgres_ami=$(POSTGRES_AMI)" ; \
	terraform output -json > terraform-outputs.json ; \
	../scripts/generate_artifacts.sh


destroy:
	terraform destroy -auto-approve \
		-var="vpc_id=$(VPC_ID)" \
		-var="private_subnet_id=$(PRIVATE_SUBNET_ID)" \
		-var="s3_bucket=$(S3_BUCKET)" \
		-var="key_name=$(KEY_NAME)" \
		-var="airflow_ami=$(AIRFLOW_AMI)" \
		-var="postgres_ami=$(POSTGRES_AMI)" \

start:
	aws ec2 start-instances \
		--instance-ids $(shell terraform output -raw airflow_instance_id) \
					   $(shell terraform output -raw postgres_instance_id)

stop:
	aws ec2 stop-instances \
		--instance-ids $(shell terraform output -raw airflow_instance_id) \
					   $(shell terraform output -raw postgres_instance_id)

