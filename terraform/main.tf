terraform {
  required_providers {
    aws = {
      source  = "hashicorp/aws"
      version = "~> 6.0"
    }

    archive = {
      source  = "hashicorp/archive"
      version = "~> 2.0"
    }
  }
}
provider "aws" {
  region              = "us-east-1"
  profile             = "cloud-resume-test"
  allowed_account_ids = ["801289882614"]
}

