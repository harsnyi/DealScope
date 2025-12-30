output "private_ip" {
    value = aws_instance.postgres.private_ip
}

output "public_ip" {
    value = aws_instance.postgres.public_ip
}

output "private_dns" {
    value = aws_instance.postgres.private_dns
}

output "instance_id" {
    value = aws_instance.postgres.id
}
