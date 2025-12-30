output "private_ip" {
    value = aws_instance.postgres.private_ip
}

output "private_dns" {
    value = aws_instance.postgres.private_dns
}
