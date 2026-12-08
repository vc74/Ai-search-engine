use actix_web::{middleware, web, App, HttpServer};
use env_logger::Env;

mod domain_discovery;
mod handler;
mod parquet_reader;
mod result_serializer;
mod sector_processor;

#[actix_web::main]
async fn main() -> std::io::Result<()> {
    env_logger::init_from_env(Env::default().default_filter_or("info"));

    let host = std::env::var("HOST").unwrap_or_else(|_| "0.0.0.0".to_string());
    let port: u16 = std::env::var("PORT")
        .unwrap_or_else(|_| "9000".to_string())
        .parse()
        .unwrap_or(9000);

    log::info!("Starting rust-engine on {}:{}", host, port);

    HttpServer::new(|| {
        App::new()
            .wrap(middleware::Logger::default())
            .route("/internal/health", web::get().to(handler::health))
            .route("/internal/domain-discovery", web::post().to(handler::domain_discovery))
    })
    .bind((host.as_str(), port))?
    .run()
    .await
}
