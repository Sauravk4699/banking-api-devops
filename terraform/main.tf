terraform {
  required_providers {
    local = {
      source  = "hashicorp/local"
      version = "~> 2.5"
    }
  }
}

resource "local_file" "banking_api" {
  filename = "${path.module}/banking-api-info.txt"
  content  = "${var.app_name} - Version ${var.app_version}"
}