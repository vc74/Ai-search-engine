-- =============================================================
-- AI Search Engine — Seed Data
-- Database: ai_search_engine
--
-- Prerequisites: schema.sql (or 001_initial.sql) must be applied first.
-- Run:
--   psql -U <user> -d ai_search_engine -f seed.sql
-- =============================================================

-- =============================================================
-- Sectors
-- =============================================================
INSERT INTO sectors (sector_name, sector_code, description, is_active)
VALUES
    ('Technology', 'TECH', 'Technology, software, hardware, and digital innovation topics.', true),
    ('Medical',    'MED',  'Health, medicine, clinical research, and public health topics.',  true)
ON CONFLICT (sector_code) DO NOTHING;

-- =============================================================
-- Categories — Technology
-- =============================================================
INSERT INTO categories (sector_id, category_name, description, is_active)
SELECT s.id, c.category_name, c.description, true
FROM   sectors s,
       (VALUES
           ('Programming Languages', 'Languages used to write software, compilers, and runtimes.'),
           ('Artificial Intelligence', 'Machine learning, deep learning, NLP, and AI research.'),
           ('Cloud Computing', 'Cloud platforms, infrastructure as a service, and distributed systems.'),
           ('Cybersecurity', 'Information security, penetration testing, and threat intelligence.'),
           ('Web Development', 'Frontend and backend web technologies, frameworks, and protocols.'),
           ('Databases', 'Relational, NoSQL, and distributed database systems.'),
           ('DevOps', 'Continuous integration, delivery, containerisation, and site reliability.'),
           ('Mobile Development', 'iOS, Android, and cross-platform mobile application development.')
       ) AS c(category_name, description)
WHERE  s.sector_code = 'TECH'
ON CONFLICT DO NOTHING;

-- =============================================================
-- Categories — Medical
-- =============================================================
INSERT INTO categories (sector_id, category_name, description, is_active)
SELECT s.id, c.category_name, c.description, true
FROM   sectors s,
       (VALUES
           ('General Medicine',  'Primary care, diagnostics, and general clinical practice.'),
           ('Oncology',          'Cancer research, treatment, and clinical oncology.'),
           ('Cardiology',        'Heart disease, cardiovascular research, and interventional cardiology.'),
           ('Neurology',         'Neurological disorders, brain research, and neuroscience.'),
           ('Pharmacology',      'Drug development, pharmacokinetics, and clinical pharmacology.'),
           ('Public Health',     'Epidemiology, health policy, and population health.'),
           ('Mental Health',     'Psychiatry, psychology, and mental health services.'),
           ('Pediatrics',        'Child health, development, and paediatric medicine.')
       ) AS c(category_name, description)
WHERE  s.sector_code = 'MED'
ON CONFLICT DO NOTHING;

-- =============================================================
-- Domain Registry — Technology (sector TECH)
-- =============================================================
INSERT INTO domain_registry (
    sector_id, category_id, domain_name, domain_related_url,
    domain_type, verification_status, trust_score, is_active
)
SELECT
    s.id AS sector_id,
    cat.id AS category_id,
    d.domain_name,
    d.domain_related_url,
    'verified' AS domain_type,
    'verified' AS verification_status,
    d.trust_score,
    true AS is_active
FROM sectors s
JOIN (VALUES
    ('stackoverflow.com',       'https://stackoverflow.com',                   'Web Development',        0.90),
    ('github.com',              'https://github.com',                          'DevOps',                 0.95),
    ('developer.mozilla.org',   'https://developer.mozilla.org',               'Web Development',        0.95),
    ('docs.python.org',         'https://docs.python.org',                     'Programming Languages',  0.98),
    ('pytorch.org',             'https://pytorch.org',                         'Artificial Intelligence',0.95),
    ('huggingface.co',          'https://huggingface.co',                      'Artificial Intelligence',0.92),
    ('arxiv.org',               'https://arxiv.org',                           'Artificial Intelligence',0.90),
    ('techcrunch.com',          'https://techcrunch.com',                      'Web Development',        0.65),
    ('wired.com',               'https://www.wired.com',                       'Web Development',        0.65),
    ('arstechnica.com',         'https://arstechnica.com',                     'Web Development',        0.65),
    ('theverge.com',            'https://www.theverge.com',                    'Web Development',        0.60),
    ('openai.com',              'https://openai.com',                          'Artificial Intelligence',0.90),
    ('deeplearning.ai',         'https://www.deeplearning.ai',                 'Artificial Intelligence',0.88),
    ('cloud.google.com',        'https://cloud.google.com',                    'Cloud Computing',        0.97),
    ('aws.amazon.com',          'https://aws.amazon.com',                      'Cloud Computing',        0.97),
    ('kubernetes.io',           'https://kubernetes.io',                       'DevOps',                 0.96),
    ('docker.com',              'https://www.docker.com',                      'DevOps',                 0.94),
    ('postgresql.org',          'https://www.postgresql.org',                  'Databases',              0.98),
    ('redis.io',                'https://redis.io',                            'Databases',              0.95),
    ('nginx.org',               'https://nginx.org',                           'Web Development',        0.93)
) AS d(domain_name, domain_related_url, category_name, trust_score)
  ON (true)
JOIN categories cat
  ON cat.category_name = d.category_name
 AND cat.sector_id = s.id
WHERE s.sector_code = 'TECH'
ON CONFLICT (domain_name) DO NOTHING;

-- =============================================================
-- Domain Registry — Medical (sector MED)
-- =============================================================
INSERT INTO domain_registry (
    sector_id, category_id, domain_name, domain_related_url,
    domain_type, verification_status, trust_score, is_active
)
SELECT
    s.id AS sector_id,
    cat.id AS category_id,
    d.domain_name,
    d.domain_related_url,
    'verified' AS domain_type,
    'verified' AS verification_status,
    d.trust_score,
    true AS is_active
FROM sectors s
JOIN (VALUES
    ('who.int',                       'https://www.who.int',                              'Public Health',   0.99),
    ('nih.gov',                       'https://www.nih.gov',                              'General Medicine',0.99),
    ('mayoclinic.org',                'https://www.mayoclinic.org',                       'General Medicine',0.97),
    ('cdc.gov',                       'https://www.cdc.gov',                              'Public Health',   0.99),
    ('medlineplus.gov',               'https://medlineplus.gov',                          'General Medicine',0.98),
    ('pubmed.ncbi.nlm.nih.gov',       'https://pubmed.ncbi.nlm.nih.gov',                  'General Medicine',0.99),
    ('webmd.com',                     'https://www.webmd.com',                            'General Medicine',0.70),
    ('healthline.com',                'https://www.healthline.com',                       'General Medicine',0.68),
    ('medscape.com',                  'https://www.medscape.com',                         'General Medicine',0.80),
    ('ncbi.nlm.nih.gov',              'https://www.ncbi.nlm.nih.gov',                     'General Medicine',0.99)
) AS d(domain_name, domain_related_url, category_name, trust_score)
  ON (true)
JOIN categories cat
  ON cat.category_name = d.category_name
 AND cat.sector_id = s.id
WHERE s.sector_code = 'MED'
ON CONFLICT (domain_name) DO NOTHING;
