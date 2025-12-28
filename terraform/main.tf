provider "aws" {
    region = "eu-north-1"
}

module "airflow_sg" {
    source = "./modules/airflow_security_group"
    vpc_id = var.vpc_id
}

module "airflow_ec2" {
    source        = "./modules/ec2_airflow"
    ami           = var.airflow_ami
    instance_type = "t3.medium"
    key_name      = var.key_name
    sg_id         = module.airflow_sg.sg_id
}

module "worker_sg" {
    source        = "./modules/security_group"
    vpc_id        = var.vpc_id
    airflow_sg_id = module.airflow_sg.sg_id
}

module "worker_iam" {
    source    = "./modules/iam_role"
    s3_bucket = var.s3_bucket
}

module "worker_ec2" {
    source               = "./modules/ec2_worker"
    ami                  = var.worker_ami
    instance_type        = var.worker_type
    key_name             = var.key_name
    iam_instance_profile = module.worker_iam.instance_profile
    sg_id                = module.worker_sg.sg_id
}
