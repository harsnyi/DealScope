output "postgres_public_ip" {
    value = module.postgres_ec2.public_ip
}

output "postgres_private_ip" {
    value = module.postgres_ec2.private_ip
}

output "airflow_public_ip" {
    value = module.airflow_ec2.public_ip
}

output "postgres_instance_id" {
    value = module.postgres_ec2.instance_id
}

output "airflow_instance_id" {
    value = module.airflow_ec2.instance_id
}

