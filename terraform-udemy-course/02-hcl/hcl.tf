# this block is used to configure the project
terraform {
    required_providers {
      aws = {
        source = "hashicorp/aws"
        version = "5.37.0"
      }
    }
}


# actively managed by us in this terraform project
# resource keyword <-> Type of resource <-> label
resource "aws_s3_bucket" "my_bucket" {
    bucket = "my-sample-bucket"
}



# data is used to pull resources that aren't used in the terraform project
data "aws_s3_bucket" "my_external_bucket" {
    bucket = "not-managed-by-us-bucket"
} 

# similar to function parameters in normal code
variable "bucket_name" {
    type = string
    description = "my variable used to set bucket name"
    default = "my_default_bucket_name"
}

resource "aws_s3_bucket" "my_second_bucket" {
    bucket = var.bucket_name
}

#output will give the informaton back to the person running the terraform commands
output "bucket_id" {
    value = aws_s3_bucket.my_second_bucket.id
}

# temporary variables to store temporary information during the functions execution
locals {
    local_example = "this is a local variable"
}

output "local_variable" {
    value = local.local_example
}


# modules allow you to have different parts of the IaC in different files
module "my_module" {
    source = "./module-example"
}