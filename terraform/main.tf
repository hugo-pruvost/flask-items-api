terraform {
  required_providers {
    render = {
      source  = "render-oss/render"
      version = "~> 1.9"
    }
  }
}

# Les identifiants sont lus dans les variables d'environnement
# RENDER_API_KEY et RENDER_OWNER_ID (secrets GitHub)
provider "render" {
  wait_for_deploy_completion = true
}

# Application Render déployée depuis l'image GHCR
resource "render_web_service" "api" {
  name              = "flask-items-api"
  plan              = "free"
  region            = "frankfurt"
  health_check_path = "/"

  runtime_source = {
    image = {
      image_url = "ghcr.io/hugo-pruvost/flask-items-api"
      tag       = "latest"
    }
  }

  env_vars = {
    PORT     = { value = "5000" }
    APP_NAME = { value = "flask-items-api" }
  }
}

output "url" {
  value = render_web_service.api.url
}