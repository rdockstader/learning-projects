# Terraform Udemy Course

My hands-on exercises from the Udemy course
[Mastering Terraform: Beginner to Expert](https://www.udemy.com/course/mastering-terraform-beginner-to-expert/).

Each numbered directory is a self-contained Terraform project matching a section of the course.

## Prerequisites

- [Terraform](https://developer.hashicorp.com/terraform/install) >= 1.7.0
- An AWS account and credentials

## Setup

Credentials are supplied to the AWS provider via environment variables. Copy the
example file, fill in your own values, and source it:

```bash
cp .env.example .env
# edit .env with your AWS access key, secret key, and region
source .env
```

`.env` is gitignored so credentials are never committed.

## Usage

Work inside whichever exercise directory you want to run:

```bash
cd 03-first-tf-proj

terraform init      # download providers / configure backend
terraform plan      # preview changes
terraform apply     # create resources
terraform destroy   # tear everything back down
```

> These exercises create real AWS resources. Run `terraform destroy` when you're
> done with a section to avoid ongoing charges.

## Exercises

| Directory            | Topic                                                                 |
| -------------------- | --------------------------------------------------------------------- |
| `01-benefits-iac`    | Benefits of IaC — a VPC with public/private subnets, IGW, and route table |
| `02-hcl`             | HCL fundamentals — resources, data sources, variables, locals, outputs, modules |
| `03-first-tf-proj`   | First full project — S3 bucket with a `random_id` suffix              |
| `04-backends`        | Remote state — S3 backend configuration                               |

## Notes

- `.terraform.lock.hcl` files are committed to pin provider versions.
- `.terraform/` directories, `*.tfstate` files, and `.env` are gitignored — see
  [.gitignore](.gitignore).
- `04-backends` uses an S3 backend; that bucket must exist before running
  `terraform init` in that directory.
