terraform {
    required_version = "~> 1.0"
    required_providers {
      aws = {
        source = "hashicorp/aws"
        version = "~> 5.0"
      }
    }
}

provider "aws" {
  region = "us-west-2"
}

provider "aws" {
    region = "us-east-1"
    alias = "aws-east"
}

resource "aws_s3_bucket" "us_east_1" {
    bucket = "some-random-bukcet-name-asdfwqer1234"
    provider = aws.aws-east // this sets the provider to the secondary provider
}