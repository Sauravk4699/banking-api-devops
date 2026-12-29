output "generated_file" {
  description = "Path of the generated file"
  value       = local_file.banking_api.filename
}

output "application_version" {
  description = "Configured application version"
  value       = var.app_version
}