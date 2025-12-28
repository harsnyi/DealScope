resource "aws_instance" "airflow" {
    ami           = var.ami
    instance_type = var.instance_type
    key_name      = var.key_name

    vpc_security_group_ids = [var.sg_id]

    # Placeholder: replace this later with Docker Compose
    user_data = <<-EOF
                #!/bin/bash
                echo "Airflow placeholder VM" > /etc/motd
                EOF

    tags = {
        Name = "airflow-master"
    }
}
