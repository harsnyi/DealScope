output "worker_public_ip" {
  value = module.worker_ec2.public_ip
}

output "worker_instance_id" {
  value = module.worker_ec2.instance_id
}
