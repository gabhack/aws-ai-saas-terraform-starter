variable "aws_region" {
  type    = string
  default = "us-east-1"
}

variable "app_name" {
  type    = string
  default = "aws-ai-saas-api"
}

variable "github_repo" {
  type        = string
  description = "GitHub org/repo allowed to assume the OIDC deploy role (e.g., myorg/myrepo)"
}
