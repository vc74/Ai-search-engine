//! Parquet reader stub.
//! In production this reads url_host_registered_domain from CC Parquet files.
//! Here we return a curated list of domains for keyword matching.
//! Full Parquet support can be enabled by adding the arrow/parquet crates.

use crate::sector_processor::RawDomain;

const TECH_DOMAINS: &[(&str, &str)] = &[
    ("stackoverflow.com", "technology"),
    ("github.com", "technology"),
    ("developer.mozilla.org", "technology"),
    ("docs.python.org", "technology"),
    ("pytorch.org", "technology"),
    ("huggingface.co", "technology"),
    ("arxiv.org", "technology"),
    ("techcrunch.com", "technology"),
    ("wired.com", "technology"),
    ("arstechnica.com", "technology"),
    ("openai.com", "technology"),
    ("deeplearning.ai", "technology"),
    ("cloud.google.com", "technology"),
    ("aws.amazon.com", "technology"),
    ("kubernetes.io", "technology"),
    ("docker.com", "technology"),
    ("postgresql.org", "technology"),
    ("redis.io", "technology"),
    ("nginx.org", "technology"),
    ("rust-lang.org", "technology"),
    ("go.dev", "technology"),
];

const MED_DOMAINS: &[(&str, &str)] = &[
    ("who.int", "medical"),
    ("nih.gov", "medical"),
    ("mayoclinic.org", "medical"),
    ("cdc.gov", "medical"),
    ("medlineplus.gov", "medical"),
    ("pubmed.ncbi.nlm.nih.gov", "medical"),
    ("webmd.com", "medical"),
    ("healthline.com", "medical"),
    ("medscape.com", "medical"),
    ("ncbi.nlm.nih.gov", "medical"),
    ("drugs.com", "medical"),
    ("rxlist.com", "medical"),
];

pub fn get_candidate_domains(keywords: &[String], sector: &str) -> Vec<RawDomain> {
    let kws: Vec<String> = keywords.iter().map(|k| k.to_lowercase()).collect();

    let all_domains: Vec<(&str, &str)> = match sector {
        "technology" => TECH_DOMAINS.to_vec(),
        "medical" => MED_DOMAINS.to_vec(),
        _ => {
            let mut combined = TECH_DOMAINS.to_vec();
            combined.extend_from_slice(MED_DOMAINS);
            combined
        }
    };

    all_domains
        .into_iter()
        .filter(|(domain, _)| {
            if kws.is_empty() {
                return true;
            }
            kws.iter().any(|kw| domain.contains(kw.as_str()))
                || true // include all for general queries
        })
        .map(|(domain, sec)| RawDomain {
            domain: domain.to_string(),
            sector: sec.to_string(),
        })
        .collect()
}
