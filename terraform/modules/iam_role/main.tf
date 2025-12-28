resource "aws_iam_role" "worker_role" {
    name = "ds_worker_role"

    assume_role_policy = jsonencode({
        Version = "2012-10-17"
        Statement = [{
        Action = "sts:AssumeRole"
        Effect = "Allow"
        Principal = { Service = "ec2.amazonaws.com" }
        }]
    })
}

resource "aws_iam_role_policy" "s3_access" {
    name = "ds_worker_s3_access"
    role = aws_iam_role.worker_role.id

    policy = jsonencode({
        Version = "2012-10-17"
        Statement = [{
        Action   = ["s3:GetObject", "s3:PutObject", "s3:ListBucket"]
        Effect   = "Allow"
        Resource = [
            "arn:aws:s3:::${var.s3_bucket}",
            "arn:aws:s3:::${var.s3_bucket}/*"
        ]
        }]
    })
}

resource "aws_iam_instance_profile" "worker_profile" {
    name = "ds_worker_profile"
    role = aws_iam_role.worker_role.name
}
