variable "aws_region" {
  description = "AWS region to deploy resources"
  type        = string
  default     = "us-east-1"
}

variable "bucket_name" {
  description = "Name of the S3 bucket"
  type        = string
  default     = "tdl-74-test-bucket"
}

variable "environment" {
  description = "Deployment environment"
  type        = string
  default     = "dev"
}
