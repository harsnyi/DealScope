provider "aws" {
    region = "eu-north-1"
}

module "airflow_sg" {
    source = "./modules/sg_airflow"
    vpc_id = var.vpc_id
}

module "airflow_ec2" {
    source        = "./modules/ec2_airflow"
    ami           = var.airflow_ami
    instance_type = "t3.large"
    key_name      = var.key_name
    sg_id         = module.airflow_sg.sg_id
}

module "postgres_sg" {
    source        = "./modules/sg_db"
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
}

module "scraper_lambda" {
    source           = "./modules/lambda_scraper"
    docker_image_uri = "597302606158.dkr.ecr.eu-north-1.amazonaws.com/deal_scope/default:latest"
}