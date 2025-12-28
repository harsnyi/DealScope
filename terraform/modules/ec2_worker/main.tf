resource "aws_instance" "worker" {
    ami                    = var.ami
    instance_type          = var.instance_type
    key_name               = var.key_name
    iam_instance_profile   = var.iam_instance_profile
    vpc_security_group_ids = [var.sg_id]
    user_data              = file("${path.module}/../../user_data.sh")
    associate_public_ip_address = true

    tags = {
        Name = "ds-worker"
    }
}
