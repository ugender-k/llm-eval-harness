# One short-lived GPU instance. Drive it with run.sh, which always destroys it.
terraform {
  required_version = ">= 1.7"
  required_providers {
    aws = {
      source  = "hashicorp/aws"
      version = "~> 6.0"
    }
  }
}

variable "region" {
  type    = string
  default = "ap-south-1"
}

variable "instance_type" {
  description = "x86_64 NVIDIA instance type. No default: it decides the bill, so the owner chooses it."
  type        = string
}

variable "availability_zone" {
  description = "Set this to try another zone after InsufficientInstanceCapacity."
  type        = string
  default     = null
}

variable "client_cidr" {
  type = string
  validation {
    condition     = can(cidrnetmask(var.client_cidr)) && endswith(var.client_cidr, "/32")
    error_message = "Use one trusted IPv4 address ending in /32."
  }
}

variable "public_key" {
  type = string
}

# These values are written into a root shell script, so the patterns allow no quoting characters.
variable "model" {
  description = "Ungated Hugging Face model id. No default: the reference model is the owner's choice."
  type        = string
  validation {
    condition     = can(regex("^[A-Za-z0-9._-]+/[A-Za-z0-9._-]+$", var.model))
    error_message = "Use an org/name model id."
  }
}

variable "model_revision" {
  type = string
  validation {
    condition     = can(regex("^[0-9a-f]{40}$", var.model_revision))
    error_message = "Pin the full 40-character commit hash."
  }
}

variable "precision" {
  description = "vLLM --dtype. A pre-quantised checkpoint is detected from its own config."
  type        = string
  default     = "bfloat16"
  validation {
    condition     = contains(["bfloat16", "float16", "auto"], var.precision)
    error_message = "Use bfloat16, float16 or auto."
  }
}

variable "max_model_len" {
  type    = number
  default = 4096
}

variable "max_hours" {
  description = "The instance powers itself off, and so terminates, this long after boot."
  type        = number
  default     = 2
  validation {
    condition     = var.max_hours >= 1 && var.max_hours <= 8 && floor(var.max_hours) == var.max_hours
    error_message = "Use a whole number of hours from 1 to 8."
  }
}

variable "volume_gb" {
  description = "Must hold the AMI, the vLLM image (9 GB compressed) and the weights."
  type        = number
  default     = 200
}

locals {
  project = "llm-eval-harness" # run.sh searches for leftovers by this tag
}

provider "aws" {
  region      = var.region
  max_retries = 4 # the default, 25, hides a full zone behind an hour of silent retries
  default_tags {
    tags = { Project = local.project }
  }
}

data "aws_vpc" "default" {
  default = true
}

# Not every zone in a region offers every GPU type.
data "aws_ec2_instance_type_offerings" "zones" {
  location_type = "availability-zone"
  filter {
    name   = "instance-type"
    values = [var.instance_type]
  }
  lifecycle {
    postcondition {
      condition     = length(self.locations) > 0
      error_message = "This region does not offer that instance type."
    }
  }
}

data "aws_subnets" "public" {
  filter {
    name   = "vpc-id"
    values = [data.aws_vpc.default.id]
  }
  filter {
    name   = "default-for-az"
    values = ["true"]
  }
  filter {
    name   = "availability-zone"
    values = var.availability_zone == null ? data.aws_ec2_instance_type_offerings.zones.locations : [var.availability_zone]
  }
  lifecycle {
    postcondition {
      condition     = length(self.ids) > 0
      error_message = "No default subnet in a zone that offers this instance type."
    }
  }
}

# Ships the NVIDIA driver, Docker and the NVIDIA container toolkit. Login user: ubuntu.
data "aws_ami" "gpu" {
  most_recent = true
  owners      = ["amazon"]
  filter {
    name   = "name"
    values = ["Deep Learning Base OSS Nvidia Driver GPU AMI (Ubuntu 24.04) ????????"]
  }
  filter {
    name   = "architecture"
    values = ["x86_64"]
  }
}

resource "aws_key_pair" "run" {
  key_name_prefix = "llm-eval-"
  public_key      = var.public_key
}

resource "aws_security_group" "run" {
  name_prefix = "llm-eval-"
  description = "SSH from one address. vLLM listens on loopback only."
  vpc_id      = data.aws_vpc.default.id
  ingress {
    from_port   = 22
    to_port     = 22
    protocol    = "tcp"
    cidr_blocks = [var.client_cidr]
  }
  egress {
    from_port   = 0
    to_port     = 0
    protocol    = "-1"
    cidr_blocks = ["0.0.0.0/0"]
  }
}

resource "aws_instance" "gpu" {
  ami                                  = data.aws_ami.gpu.id
  instance_type                        = var.instance_type
  subnet_id                            = sort(data.aws_subnets.public.ids)[0]
  associate_public_ip_address          = true
  key_name                             = aws_key_pair.run.key_name
  vpc_security_group_ids               = [aws_security_group.run.id]
  instance_initiated_shutdown_behavior = "terminate"

  # Readable by anything on the instance and stored in state: never put a secret here.
  user_data = join("\n", [
    "#!/bin/bash",
    "MODEL='${var.model}'",
    "MODEL_REVISION='${var.model_revision}'",
    "PRECISION='${var.precision}'",
    "MAX_MODEL_LEN='${var.max_model_len}'",
    "MAX_HOURS='${var.max_hours}'",
    file("${path.module}/bootstrap.sh"),
  ])
  user_data_replace_on_change = true

  metadata_options {
    http_tokens                 = "required"
    http_put_response_hop_limit = 1
  }

  root_block_device {
    volume_type           = "gp3"
    volume_size           = var.volume_gb
    encrypted             = true
    delete_on_termination = true
    tags                  = { Name = local.project, Project = local.project }
  }

  tags = { Name = local.project }
}

output "public_ip" {
  value = aws_instance.gpu.public_ip
}

output "security_group_id" {
  value = aws_security_group.run.id
}
