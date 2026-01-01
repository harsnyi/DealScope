resource "aws_instance" "postgres" {
    ami                    = var.ami
    instance_type          = var.instance_type
    key_name               = var.key_name
    vpc_security_group_ids = [var.sg_id]
    subnet_id              = var.subnet_id

    tags = {
        Name = "ds-db"
    }
}

resource "aws_ebs_volume" "postgres_data" {
    availability_zone = aws_instance.postgres.availability_zone
    size              = var.volume_size
    type              = "gp3"

    tags = {
        Name = "postgres-data"
    }

    lifecycle {
        prevent_destroy = false
    }
}

resource "aws_volume_attachment" "postgres_attach" {
    device_name = "/dev/xvdf"
    volume_id   = aws_ebs_volume.postgres_data.id
    instance_id = aws_instance.postgres.id
}
