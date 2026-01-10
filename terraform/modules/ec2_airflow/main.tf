resource "aws_iam_role" "airflow_role" {
    name = "airflow-ec2-role"

    assume_role_policy = jsonencode({
        Version = "2012-10-17"
        Statement = [
        {
            Effect = "Allow"
            Principal = {
            Service = "ec2.amazonaws.com"
            }
            Action = "sts:AssumeRole"
        }
        ]
    })
}

resource "aws_iam_instance_profile" "airflow_profile" {
    name = "airflow-ec2-profile"
    role = aws_iam_role.airflow_role.name
}

resource "aws_iam_policy" "airflow_s3_read" {
    name        = "airflow-s3-read-deal-scope-data"
    description = "Allow Airflow to read from deal-scope-data bucket"

    policy = jsonencode({
        Version = "2012-10-17"
        Statement = [
        {
            Effect = "Allow"
            Action = [
            "s3:GetObject",
            "s3:HeadObject",
            "s3:ListBucket"
            ]
            Resource = [
            "arn:aws:s3:::deal-scope-data",
            "arn:aws:s3:::deal-scope-data/*"
            ]
        }
        ]
    })
    }

resource "aws_iam_role_policy_attachment" "airflow_s3_read_attach" {
    role       = aws_iam_role.airflow_role.name
    policy_arn = aws_iam_policy.airflow_s3_read.arn
}


resource "aws_instance" "airflow" {
    ami           = var.ami
    instance_type = var.instance_type
    key_name      = var.key_name

    iam_instance_profile = aws_iam_instance_profile.airflow_profile.name

    vpc_security_group_ids = [var.sg_id]

    root_block_device {
        volume_size = 30
        volume_type = "gp3"
    }

    tags = {
        Name = "airflow-master"
    }
}
