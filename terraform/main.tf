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

module "postgres_sg" {
    source        = "./modules/db_sg"
    vpc_id        = var.vpc_id
    airflow_sg_id = module.airflow_sg.sg_id
}

module "postgres_ec2" {
    source            = "./modules/ec2_db"
    ami               = var.postgres_ami
    instance_type     = "t3.medium"
    key_name          = var.key_name
    subnet_id         = var.private_subnet_id
    sg_id             = module.postgres_sg.sg_id

    postgres_user     = "airflow"
    postgres_password = var.postgres_password
    postgres_db       = "airflow"
}