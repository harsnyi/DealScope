resource "aws_iam_role" "lambda_role" {
    name = "default-lambda-role"
    assume_role_policy = jsonencode({
        Version = "2012-10-17"
        Statement = [
        {
            Action    = "sts:AssumeRole"
            Effect    = "Allow"
            Principal = {
            Service = "lambda.amazonaws.com"
            }
        }
        ]
    })
}

resource "aws_iam_policy" "lambda_s3_access" {
    name        = "lambda-s3-access-deal-scope-data"
    description = "Allow Lambda to read and write objects in deal-scope-data bucket"

    policy = jsonencode({
        Version = "2012-10-17"
        Statement = [
        {
            Effect = "Allow"
            Action = [
            "s3:PutObject",
            "s3:GetObject",
            "s3:HeadObject"
            ]
            Resource = "arn:aws:s3:::deal-scope-data/*"
        },

        {
            Effect = "Allow"
            Action = [
            "s3:ListBucket"
            ]
            Resource = "arn:aws:s3:::deal-scope-data"
        }
        ]
    })
}


resource "aws_iam_role_policy_attachment" "lambda_basic_execution" {
    role       = aws_iam_role.lambda_role.name
    policy_arn = "arn:aws:iam::aws:policy/service-role/AWSLambdaBasicExecutionRole"
}

resource "aws_iam_role_policy_attachment" "lambda_s3_access" {
    role       = aws_iam_role.lambda_role.name
    policy_arn = aws_iam_policy.lambda_s3_access.arn
}

resource "aws_lambda_function" "scraper" {
    function_name = "scraper-lambda"
    package_type  = "Image"
    image_uri     = var.docker_image_uri
    role          = aws_iam_role.lambda_role.arn
    architectures = ["arm64"]
    timeout     = 900
    memory_size = 1024
}
