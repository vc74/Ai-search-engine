use actix_web::{web, HttpResponse, Responder};
use serde::{Deserialize, Serialize};

use crate::domain_discovery::discover_domains;
use crate::result_serializer::serialize_response;

#[derive(Deserialize)]
pub struct DiscoveryRequest {
    pub keywords: Vec<String>,
    pub sector: Option<String>,
    pub limit: Option<usize>,
}

#[derive(Serialize)]
pub struct HealthResponse {
    pub status: String,
    pub service: String,
}

pub async fn health() -> impl Responder {
    HttpResponse::Ok().json(HealthResponse {
        status: "healthy".to_string(),
        service: "rust-engine".to_string(),
    })
}

pub async fn domain_discovery(body: web::Json<DiscoveryRequest>) -> impl Responder {
    let limit = body.limit.unwrap_or(20).min(100);
    let sector = body.sector.clone().unwrap_or_else(|| "both".to_string());

    let domains = discover_domains(&body.keywords, &sector, limit);
    let response = serialize_response(domains);
    HttpResponse::Ok().json(response)
}
