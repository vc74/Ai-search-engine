use crate::parquet_reader::get_candidate_domains;
use crate::sector_processor::{DomainCandidate, assign_sector};

pub fn discover_domains(
    keywords: &[String],
    sector: &str,
    limit: usize,
) -> Vec<DomainCandidate> {
    let candidates = get_candidate_domains(keywords, sector);
    let mut results: Vec<DomainCandidate> = candidates
        .into_iter()
        .map(|d| assign_sector(d, sector))
        .collect();

    // Sort by score descending
    results.sort_by(|a, b| b.score.partial_cmp(&a.score).unwrap_or(std::cmp::Ordering::Equal));
    results.truncate(limit);
    results
}
