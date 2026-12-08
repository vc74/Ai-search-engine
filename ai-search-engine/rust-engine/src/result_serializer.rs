use serde::Serialize;
use crate::sector_processor::DomainCandidate;

#[derive(Serialize)]
pub struct DiscoveryResponse {
    pub domains: Vec<DomainCandidate>,
    pub total: usize,
}

pub fn serialize_response(domains: Vec<DomainCandidate>) -> DiscoveryResponse {
    let total = domains.len();
    DiscoveryResponse { domains, total }
}
