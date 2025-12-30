variable "vpc_id" {
    description = "VPC ID where all resources are deployed"
    type        = string
}

variable "private_subnet_id" {
    description = "Private subnet ID for Postgres EC2"
    type        = string
}

variable "airflow_ami" {
    description = "AMI ID for Airflow EC2 instance"
    type        = string
}

variable "postgres_ami" {
    description = "AMI ID for Postgres EC2 instance"
    type        = string
}

variable "key_name" {
    description = "SSH key pair name"
    type        = string
}

variable "postgres_password" {
    description = "Postgres password for Airflow metadata DB"
    type        = string
    sensitive   = true
}

variable "s3_bucket" {
    description = "S3 bucket for Airflow artifacts (DAGs, configs)"
    type        = string
}
