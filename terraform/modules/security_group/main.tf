resource "aws_security_group" "worker_sg" {
    name   = "worker-sg"
    vpc_id = var.vpc_id

    ingress {
        description     = "SSH from Airflow"
        from_port       = 22
        to_port         = 22
        protocol        = "tcp"
        security_groups = [var.airflow_sg_id]
    }

    egress {
        from_port   = 0
        to_port     = 0
        protocol    = "-1"
        cidr_blocks = ["0.0.0.0/0"]
    }
}
