resource "aws_instance" "airflow" {
    ami           = var.ami
    instance_type = var.instance_type
    key_name      = var.key_name

    vpc_security_group_ids = [var.sg_id]

    root_block_device {
        volume_size = 30
        volume_type = "gp3"
    }

    tags = {
        Name = "airflow-master"
    }
}
