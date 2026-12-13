terraform {
  required_version = ">= 1.5.0"
  required_providers {
    azurerm = {
      source  = "hashicorp/azurerm"
      version = "~> 3.100"
    }
  }
}

provider "azurerm" {
  features {}
}

variable "resource_group_name" {
  type    = string
  default = "rg-observability-prod"
}

variable "location" {
  type    = string
  default = "eastus2"
}

variable "oncall_email" {
  type    = string
  default = "oncall-sre@enterprise-prod.example.com"
}

resource "azurerm_resource_group" "obs" {
  name     = var.resource_group_name
  location = var.location
}

resource "azurerm_log_analytics_workspace" "obs" {
  name                = "law-enterprise-sre-prod"
  location            = azurerm_resource_group.obs.location
  resource_group_name = azurerm_resource_group.obs.name
  sku                 = "PerGB2018"
  retention_in_days   = 90
}

resource "azurerm_application_insights" "apm" {
  name                = "appi-enterprise-payments-prod"
  location            = azurerm_resource_group.obs.location
  resource_group_name = azurerm_resource_group.obs.name
  workspace_id        = azurerm_log_analytics_workspace.obs.id
  application_type    = "web"
}

resource "azurerm_monitor_action_group" "sre" {
  name                = "ag-sre-escalation"
  resource_group_name = azurerm_resource_group.obs.name
  short_name          = "SREOnCall"

  email_receiver {
    name          = "SREPrimaryEmail"
    email_address = var.oncall_email
  }
}

output "app_insights_instrumentation_key" {
  value     = azurerm_application_insights.apm.instrumentation_key
  sensitive = true
}

output "log_analytics_workspace_id" {
  value = azurerm_log_analytics_workspace.obs.id
}
