use serde::Serialize;

#[derive(Clone, Debug)]
pub struct RawDomain {
    pub domain: String,
    pub sector: String,
}

#[derive(Clone, Debug, Serialize)]
pub struct DomainCandidate {
    pub domain: String,
    pub sector: String,
    pub category: String,
    pub score: f64,
}

pub fn assign_sector(raw: RawDomain, requested_sector: &str) -> DomainCandidate {
    let category = match raw.sector.as_str() {
        "technology" => infer_tech_category(&raw.domain),
        "medical" => infer_med_category(&raw.domain),
        _ => "general".to_string(),
    };

    // Higher score for exact sector match
    let score = if requested_sector == "both" || requested_sector == "auto" || raw.sector == requested_sector {
        0.8
    } else {
        0.5
    };

    DomainCandidate {
        domain: raw.domain,
        sector: raw.sector,
        category,
        score,
    }
}

fn infer_tech_category(domain: &str) -> String {
    if domain.contains("stackoverflow") || domain.contains("github") || domain.contains("docs.") {
        "Programming Languages".to_string()
    } else if domain.contains("pytorch") || domain.contains("huggingface") || domain.contains("openai") || domain.contains("deeplearning") {
        "Artificial Intelligence".to_string()
    } else if domain.contains("cloud") || domain.contains("aws") || domain.contains("kubernetes") || domain.contains("docker") {
        "Cloud Computing".to_string()
    } else if domain.contains("postgresql") || domain.contains("redis") {
        "Databases".to_string()
    } else {
        "Technology".to_string()
    }
}

fn infer_med_category(domain: &str) -> String {
    if domain.contains("pubmed") || domain.contains("ncbi") || domain.contains("arxiv") {
        "Medical Research".to_string()
    } else if domain.contains("drugs") || domain.contains("rx") || domain.contains("medscape") {
        "Pharmacology".to_string()
    } else if domain.contains("who") || domain.contains("cdc") || domain.contains("nih") {
        "Public Health".to_string()
    } else {
        "General Medicine".to_string()
    }
}
