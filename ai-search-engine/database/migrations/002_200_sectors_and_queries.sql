-- =============================================================
-- Migration: 002_200_sectors_and_queries.sql
-- Generated automatically from artifacts/sector_queries_2000.json
-- DO NOT hand-edit — regenerate with scripts/generate_002_migration.py
--
-- What this migration does (all operations are idempotent):
--   1. Adds parent_category column to sectors.
--   2. Sets parent_category on the two existing sectors (1=TECH, 2=MED)
--      without changing their id, sector_name, or sector_code.
--   3. Inserts sectors 3-200 with explicit IDs; skips on conflict.
--   4. Resets the sectors sequence to MAX(id).
--   5. Creates sector_queries table with UNIQUE(sector_id, query_text).
--   6. Creates an index on sector_queries(sector_id).
--
-- Safe to run multiple times on the same database.
-- =============================================================

BEGIN;

-- ─────────────────────────────────────────────────────────────
-- 1. Add parent_category (idempotent: no-op if already exists)
-- ─────────────────────────────────────────────────────────────
ALTER TABLE sectors
    ADD COLUMN IF NOT EXISTS parent_category VARCHAR(100);

-- ─────────────────────────────────────────────────────────────
-- 2. Set parent_category on existing sectors 1 (TECH) and 2 (MED)
--    Preserves sector_name = 'Technology' / 'Medical' exactly.
-- ─────────────────────────────────────────────────────────────
UPDATE sectors
   SET parent_category = 'Information Technology & Computer Science'
 WHERE id = 1 AND sector_code = 'TECH';

UPDATE sectors
   SET parent_category = 'Medicine, Healthcare & Life Sciences'
 WHERE id = 2 AND sector_code = 'MED';

-- ─────────────────────────────────────────────────────────────
-- 3. Insert sectors 3-200 (all 198 rows, generated from JSON)
--    ON CONFLICT (id): skip — never overwrite existing rows.
--    ON CONFLICT (sector_name): also skip.
--    Both UNIQUE constraints are handled safely.
-- ─────────────────────────────────────────────────────────────
INSERT INTO sectors (id, sector_name, sector_code, parent_category, is_active)
VALUES
    (3, 'Artificial Intelligence & Machine Learning', 'AIML', 'Information Technology & Computer Science', true),
(4, 'Natural Language Processing & Speech', 'NLP', 'Information Technology & Computer Science', true),
(5, 'Computer Vision & Visual Computing', 'CVIS', 'Information Technology & Computer Science', true),
(6, 'Cloud Computing & Distributed Systems', 'CLD', 'Information Technology & Computer Science', true),
(7, 'Cybersecurity & Cryptographic Engineering', 'SEC', 'Information Technology & Computer Science', true),
(8, 'Database Systems & Data Storage', 'DBMS', 'Information Technology & Computer Science', true),
(9, 'DevOps & Site Reliability Engineering', 'SRE', 'Information Technology & Computer Science', true),
(10, 'Web Development & Frontend Architectures', 'WEBD', 'Information Technology & Computer Science', true),
(11, 'Mobile Application Engineering', 'MOB', 'Information Technology & Computer Science', true),
(12, 'Quantum Computing & Information', 'QBIT', 'Information Technology & Computer Science', true),
(13, 'Blockchain & Distributed Ledger Technology', 'BCN', 'Information Technology & Computer Science', true),
(14, 'Embedded Systems & Low-Level Firmware', 'EMB', 'Information Technology & Computer Science', true),
(15, 'Internet of Things & Edge Devices', 'IOT', 'Information Technology & Computer Science', true),
(16, 'Computer Networking & Telecommunications', 'NETW', 'Information Technology & Computer Science', true),
(17, 'Compilers & Programming Language Design', 'COMP', 'Information Technology & Computer Science', true),
(18, 'High-Performance Computing & Supercomputing', 'HPC', 'Information Technology & Computer Science', true),
(19, 'Spatial Computing & Virtual Reality', 'ARVR', 'Information Technology & Computer Science', true),
(20, 'Game Engine Development & Graphics Runtimes', 'GAME', 'Information Technology & Computer Science', true),
(21, 'Data Warehousing & Business Intelligence', 'BINT', 'Information Technology & Computer Science', true),
(22, 'API Engineering & Microservices Architecture', 'API', 'Information Technology & Computer Science', true),
(23, 'Cardiology & Vascular Medicine', 'CARD', 'Medicine, Healthcare & Life Sciences', true),
(24, 'Clinical Oncology & Cancer Biology', 'ONC', 'Medicine, Healthcare & Life Sciences', true),
(25, 'Neurology & Neurological Disorders', 'NEUR', 'Medicine, Healthcare & Life Sciences', true),
(26, 'Immunology & Allergy', 'IMM', 'Medicine, Healthcare & Life Sciences', true),
(27, 'Endocrinology & Metabolic Disorders', 'ENDO', 'Medicine, Healthcare & Life Sciences', true),
(28, 'Gastroenterology & Hepatology', 'GAST', 'Medicine, Healthcare & Life Sciences', true),
(29, 'Pulmonology & Respiratory Care', 'PULM', 'Medicine, Healthcare & Life Sciences', true),
(30, 'Nephrology & Urology', 'NEPH', 'Medicine, Healthcare & Life Sciences', true),
(31, 'Dermatology & Cutaneous Biology', 'DERM', 'Medicine, Healthcare & Life Sciences', true),
(32, 'Orthopedics & Sports Medicine', 'ORTH', 'Medicine, Healthcare & Life Sciences', true),
(33, 'Pediatrics & Neonatology', 'PEDS', 'Medicine, Healthcare & Life Sciences', true),
(34, 'Obstetrics & Gynecology', 'OBGY', 'Medicine, Healthcare & Life Sciences', true),
(35, 'Psychiatry & Clinical Psychology', 'PSYC', 'Medicine, Healthcare & Life Sciences', true),
(36, 'Pharmacology & Pharmaceutical Sciences', 'PHAR', 'Medicine, Healthcare & Life Sciences', true),
(37, 'Genomics & Personalized Medicine', 'GENO', 'Medicine, Healthcare & Life Sciences', true),
(38, 'Medical Imaging & Diagnostic Radiology', 'RAD', 'Medicine, Healthcare & Life Sciences', true),
(39, 'Epidemiology & Global Public Health', 'EPID', 'Medicine, Healthcare & Life Sciences', true),
(40, 'Biomedical Engineering & Prosthetics', 'BMED', 'Medicine, Healthcare & Life Sciences', true),
(41, 'Health Informatics & Telemedicine', 'HINF', 'Medicine, Healthcare & Life Sciences', true),
(42, 'Anesthesiology & Surgical Critical Care', 'ANES', 'Medicine, Healthcare & Life Sciences', true),
(43, 'Civil & Structural Engineering', 'CIVL', 'Engineering & Physical Infrastructure', true),
(44, 'Mechanical Engineering & Machine Design', 'MECH', 'Engineering & Physical Infrastructure', true),
(45, 'Electrical Power Systems & High-Voltage Grid', 'ELEC', 'Engineering & Physical Infrastructure', true),
(46, 'Aerospace & Aeronautical Engineering', 'AERO', 'Engineering & Physical Infrastructure', true),
(47, 'Automotive Engineering & Vehicle Systems', 'AUTO', 'Engineering & Physical Infrastructure', true),
(48, 'Robotics & Industrial Automation', 'ROB', 'Engineering & Physical Infrastructure', true),
(49, 'Semiconductor Manufacturing & Microelectronics', 'SEMI', 'Engineering & Physical Infrastructure', true),
(50, 'Chemical & Process Engineering', 'CHEME', 'Engineering & Physical Infrastructure', true),
(51, 'Materials Science & Metallurgy', 'MATS', 'Engineering & Physical Infrastructure', true),
(52, 'Marine & Naval Engineering', 'MARN', 'Engineering & Physical Infrastructure', true),
(53, 'Additive Manufacturing & 3D Printing', 'ADDM', 'Engineering & Physical Infrastructure', true),
(54, 'Nanotechnology & Nanomaterials', 'NANO', 'Engineering & Physical Infrastructure', true),
(55, 'HVAC & Thermal Environmental Systems', 'HVAC', 'Engineering & Physical Infrastructure', true),
(56, 'Fluid Dynamics & Hydraulic Engineering', 'FLUD', 'Engineering & Physical Infrastructure', true),
(57, 'Optical & Photonic Engineering', 'OPTI', 'Engineering & Physical Infrastructure', true),
(58, 'Precision Metrology & Quality Engineering', 'METR', 'Engineering & Physical Infrastructure', true),
(59, 'Geotechnical & Tunnel Engineering', 'GEOT', 'Engineering & Physical Infrastructure', true),
(60, 'Transportation & Rail Infrastructure', 'TRAN', 'Engineering & Physical Infrastructure', true),
(61, 'Acoustic Engineering & Noise Abatement', 'ACOU', 'Engineering & Physical Infrastructure', true),
(62, 'Mining Engineering & Mineral Extraction', 'MINE', 'Engineering & Physical Infrastructure', true),
(63, 'Solar Photovoltaic & Thermal Systems', 'SOLR', 'Energy, Environment & Natural Resources', true),
(64, 'Wind Energy & Turbine Aerodynamics', 'WIND', 'Energy, Environment & Natural Resources', true),
(65, 'Battery Technologies & Energy Storage', 'BATT', 'Energy, Environment & Natural Resources', true),
(66, 'Nuclear Power & Reactor Engineering', 'NUCL', 'Energy, Environment & Natural Resources', true),
(67, 'Hydroelectric Power & Dam Infrastructure', 'HYDR', 'Energy, Environment & Natural Resources', true),
(68, 'Hydrogen Production & Fuel Cells', 'HGEN', 'Energy, Environment & Natural Resources', true),
(69, 'Geothermal Energy Systems', 'GEOP', 'Energy, Environment & Natural Resources', true),
(70, 'Petroleum Exploration & Oil Refining', 'PETR', 'Energy, Environment & Natural Resources', true),
(71, 'Natural Gas Processing & LNG Infrastructure', 'NGAS', 'Energy, Environment & Natural Resources', true),
(72, 'Smart Grid & Power Distribution Management', 'SGRD', 'Energy, Environment & Natural Resources', true),
(73, 'Carbon Capture, Utilization & Storage', 'CCUS', 'Energy, Environment & Natural Resources', true),
(74, 'Climate Science & Meteorological Modeling', 'CLIM', 'Energy, Environment & Natural Resources', true),
(75, 'Water Resource Management & Hydrology', 'WATR', 'Energy, Environment & Natural Resources', true),
(76, 'Wastewater Treatment & Desalination', 'WWTR', 'Energy, Environment & Natural Resources', true),
(77, 'Solid Waste Management & Recycling', 'WAST', 'Energy, Environment & Natural Resources', true),
(78, 'Environmental Remediation & Pollution Cleanup', 'REMD', 'Energy, Environment & Natural Resources', true),
(79, 'Forestry & Silviculture Management', 'FORE', 'Energy, Environment & Natural Resources', true),
(80, 'Oceanography & Marine Ecosystems', 'OCEN', 'Energy, Environment & Natural Resources', true),
(81, 'Air Quality Engineering & Emission Abatement', 'AIRQ', 'Energy, Environment & Natural Resources', true),
(82, 'Bioenergy & Biofuel Production', 'BIOE', 'Energy, Environment & Natural Resources', true),
(83, 'Commercial & Retail Banking', 'BANK', 'Finance, Banking & Economics', true),
(84, 'Investment Banking & Capital Markets', 'IBNK', 'Finance, Banking & Economics', true),
(85, 'Quantitative Finance & Algorithmic Trading', 'QFIN', 'Finance, Banking & Economics', true),
(86, 'Asset Management & Institutional Funds', 'ASST', 'Finance, Banking & Economics', true),
(87, 'Venture Capital & Private Equity', 'VCPE', 'Finance, Banking & Economics', true),
(88, 'Fintech & Digital Payment Infrastructure', 'FNTK', 'Finance, Banking & Economics', true),
(89, 'Insurance & Actuarial Science', 'INSR', 'Finance, Banking & Economics', true),
(90, 'Financial Risk & Capital Compliance', 'FRSK', 'Finance, Banking & Economics', true),
(91, 'Corporate Treasury & Working Capital', 'TRES', 'Finance, Banking & Economics', true),
(92, 'Decentralized Finance & Digital Assets', 'DEFI', 'Finance, Banking & Economics', true),
(93, 'Central Banking & Monetary Policy', 'CENT', 'Finance, Banking & Economics', true),
(94, 'Macroeconomics & International Trade Policy', 'MACR', 'Finance, Banking & Economics', true),
(95, 'Real Estate Finance & REITs', 'REIT', 'Finance, Banking & Economics', true),
(96, 'Commodity Markets & Trade Finance', 'COMM', 'Finance, Banking & Economics', true),
(97, 'Wealth Management & Private Banking', 'WLTH', 'Finance, Banking & Economics', true),
(98, 'Forensic Accounting & Anti-Fraud Auditing', 'FORA', 'Finance, Banking & Economics', true),
(99, 'Corporate Taxation & Transfer Pricing', 'TAX', 'Finance, Banking & Economics', true),
(100, 'Consumer Credit & Credit Risk Scoring', 'CRED', 'Finance, Banking & Economics', true),
(101, 'Development Economics & Microfinance', 'DEVN', 'Finance, Banking & Economics', true),
(102, 'Sustainable Finance & ESG Investing', 'ESGF', 'Finance, Banking & Economics', true),
(103, 'Agronomy & Field Crop Science', 'AGRN', 'Agriculture, Food & Life Sciences', true),
(104, 'Livestock Management & Animal Husbandry', 'LIVE', 'Agriculture, Food & Life Sciences', true),
(105, 'Aquaculture & Commercial Fisheries', 'AQUA', 'Agriculture, Food & Life Sciences', true),
(106, 'Horticulture & Greenhouse Cultivation', 'HORT', 'Agriculture, Food & Life Sciences', true),
(107, 'Precision Agriculture & Digital AgTech', 'AGTK', 'Agriculture, Food & Life Sciences', true),
(108, 'Plant Pathology & Crop Protection', 'PLNT', 'Agriculture, Food & Life Sciences', true),
(109, 'Soil Science & Agricultural Pedology', 'SOIL', 'Agriculture, Food & Life Sciences', true),
(110, 'Food Processing & Preservation Technology', 'FOOD', 'Agriculture, Food & Life Sciences', true),
(111, 'Food Safety & Regulatory Quality Assurance', 'FSQT', 'Agriculture, Food & Life Sciences', true),
(112, 'Dairy Science & Milk Processing', 'DAIR', 'Agriculture, Food & Life Sciences', true),
(113, 'Brewing, Fermentation & Distilling Science', 'BREW', 'Agriculture, Food & Life Sciences', true),
(114, 'Human Nutrition & Dietetics', 'NUTR', 'Agriculture, Food & Life Sciences', true),
(115, 'Alternative Proteins & Cellular Agriculture', 'ALTP', 'Agriculture, Food & Life Sciences', true),
(116, 'Veterinary Medicine & Animal Health', 'VET', 'Agriculture, Food & Life Sciences', true),
(117, 'Agroforestry & Regenerative Agriculture', 'AGRF', 'Agriculture, Food & Life Sciences', true),
(118, 'Agricultural Entomology & Apiculture', 'ENTO', 'Agriculture, Food & Life Sciences', true),
(119, 'Agricultural Cold Chain & Perishable Logistics', 'COLD', 'Agriculture, Food & Life Sciences', true),
(120, 'Agricultural Machinery & Irrigation Equipment', 'AGMC', 'Agriculture, Food & Life Sciences', true),
(121, 'Viticulture & Enology', 'VITI', 'Agriculture, Food & Life Sciences', true),
(122, 'Flavor Chemistry & Food Sensory Analysis', 'FLAV', 'Agriculture, Food & Life Sciences', true),
(123, 'Astrophysics & Observational Cosmology', 'ASTRO', 'Fundamental Sciences & Mathematics', true),
(124, 'Quantum Mechanics & Subatomic Particle Physics', 'PART', 'Fundamental Sciences & Mathematics', true),
(125, 'Condensed Matter Physics & Solid-State Theory', 'COND', 'Fundamental Sciences & Mathematics', true),
(126, 'Organic Chemistry & Molecular Synthesis', 'ORGC', 'Fundamental Sciences & Mathematics', true),
(127, 'Inorganic Chemistry & Coordination Complexes', 'INOR', 'Fundamental Sciences & Mathematics', true),
(128, 'Physical Chemistry & Chemical Thermodynamics', 'PCHM', 'Fundamental Sciences & Mathematics', true),
(129, 'Biochemistry & Molecular Biophysics', 'BCHM', 'Fundamental Sciences & Mathematics', true),
(130, 'Cellular & Developmental Biology', 'CELL', 'Fundamental Sciences & Mathematics', true),
(131, 'Microbiology & Virology', 'MICR', 'Fundamental Sciences & Mathematics', true),
(132, 'Genetics & Evolutionary Biology', 'EVOL', 'Fundamental Sciences & Mathematics', true),
(133, 'Geology & Earth Geophysics', 'GEOL', 'Fundamental Sciences & Mathematics', true),
(134, 'Mineralogy & Igneous/Metamorphic Petrology', 'MINR', 'Fundamental Sciences & Mathematics', true),
(135, 'Paleontology & Geobiology', 'PALEO', 'Fundamental Sciences & Mathematics', true),
(136, 'Pure Mathematics & Number Theory', 'MATH', 'Fundamental Sciences & Mathematics', true),
(137, 'Mathematical Analysis & Differential Equations', 'ANAL', 'Fundamental Sciences & Mathematics', true),
(138, 'Topology & Differential Geometry', 'TOPO', 'Fundamental Sciences & Mathematics', true),
(139, 'Probability & Mathematical Statistics', 'STAT', 'Fundamental Sciences & Mathematics', true),
(140, 'Discrete Mathematics & Combinatorics', 'DISC', 'Fundamental Sciences & Mathematics', true),
(141, 'Planetary Science & Solar System Exploration', 'PLAN', 'Fundamental Sciences & Mathematics', true),
(142, 'Plasma Physics & Controlled Nuclear Fusion', 'PLAS', 'Fundamental Sciences & Mathematics', true),
(143, 'Constitutional & Administrative Law', 'CLAW', 'Law, Governance & Public Policy', true),
(144, 'Corporate Law & Governance', 'CORP', 'Law, Governance & Public Policy', true),
(145, 'Intellectual Property & Patent Law', 'IPLAW', 'Law, Governance & Public Policy', true),
(146, 'Criminal Law & Procedure', 'CRIM', 'Law, Governance & Public Policy', true),
(147, 'International Law & Sovereign Treaties', 'INTL', 'Law, Governance & Public Policy', true),
(148, 'Cyber Law & Data Privacy Compliance', 'CYBL', 'Law, Governance & Public Policy', true),
(149, 'Labor & Employment Law', 'LABR', 'Law, Governance & Public Policy', true),
(150, 'Environmental & Land Use Law', 'ENVL', 'Law, Governance & Public Policy', true),
(151, 'Immigration & Nationality Law', 'IMMG', 'Law, Governance & Public Policy', true),
(152, 'Antitrust & Competition Law', 'ANTI', 'Law, Governance & Public Policy', true),
(153, 'Public Administration & Civil Governance', 'PADM', 'Law, Governance & Public Policy', true),
(154, 'Diplomacy & International Relations', 'DIPL', 'Law, Governance & Public Policy', true),
(155, 'Defense Strategy & National Security', 'DEFP', 'Law, Governance & Public Policy', true),
(156, 'Urban Planning & Municipal Policy', 'URBN', 'Law, Governance & Public Policy', true),
(157, 'Emergency Management & Homeland Security', 'EMRG', 'Law, Governance & Public Policy', true),
(158, 'Public Procurement & Government Contracting', 'PROC', 'Law, Governance & Public Policy', true),
(159, 'Human Rights Law & Humanitarian Policy', 'HMRT', 'Law, Governance & Public Policy', true),
(160, 'Maritime Law & Admiralty Jurisdiction', 'ADMR', 'Law, Governance & Public Policy', true),
(161, 'Aviation Law & Airspace Regulation', 'AVIA', 'Law, Governance & Public Policy', true),
(162, 'Space Law & Orbital Policy', 'SPAC', 'Law, Governance & Public Policy', true),
(163, 'Journalism & News Media', 'JOUR', 'Media, Arts, Humanities & Design', true),
(164, 'Cinematography & Film Production', 'FILM', 'Media, Arts, Humanities & Design', true),
(165, 'Audio Production & Sound Engineering', 'MUSP', 'Media, Arts, Humanities & Design', true),
(166, 'Graphic Design & Visual Typography', 'GRPH', 'Media, Arts, Humanities & Design', true),
(167, 'Animation & CGI Visual Effects', 'ANIM', 'Media, Arts, Humanities & Design', true),
(168, 'Architectural Design & History', 'ARCH', 'Media, Arts, Humanities & Design', true),
(169, 'Industrial & Physical Product Design', 'INDD', 'Media, Arts, Humanities & Design', true),
(170, 'User Experience & Interface Design', 'UXUI', 'Media, Arts, Humanities & Design', true),
(171, 'Fashion Design & Garment Construction', 'FASH', 'Media, Arts, Humanities & Design', true),
(172, 'Book Publishing & Literary Translation', 'PUBL', 'Media, Arts, Humanities & Design', true),
(173, 'Advertising & Media Buying Strategy', 'ADVT', 'Media, Arts, Humanities & Design', true),
(174, 'Public Relations & Communications', 'PRCM', 'Media, Arts, Humanities & Design', true),
(175, 'Game Design & Narrative Systems', 'GMDN', 'Media, Arts, Humanities & Design', true),
(176, 'Museum Studies & Curatorial Preservation', 'MUSE', 'Media, Arts, Humanities & Design', true),
(177, 'Philosophy & Philosophical Ethics', 'PHIL', 'Media, Arts, Humanities & Design', true),
(178, 'History & Historiographical Analysis', 'HIST', 'Media, Arts, Humanities & Design', true),
(179, 'Linguistics & Phonetic Sciences', 'LING', 'Media, Arts, Humanities & Design', true),
(180, 'Archaeology & Heritage Preservation', 'ARCHY', 'Media, Arts, Humanities & Design', true),
(181, 'Fine Arts & Studio Painting/Sculpture', 'FINE', 'Media, Arts, Humanities & Design', true),
(182, 'Higher Education Administration', 'HIED', 'Education, Business & Logistics', true),
(183, 'K-12 Education & Classroom Pedagogy', 'K12E', 'Education, Business & Logistics', true),
(184, 'Educational Technology & E-Learning', 'EDTK', 'Education, Business & Logistics', true),
(185, 'Special Education & Adaptive Learning', 'SPED', 'Education, Business & Logistics', true),
(186, 'Corporate Training & Workforce Development', 'TRNG', 'Education, Business & Logistics', true),
(187, 'Human Resources & Talent Acquisition', 'HRTA', 'Education, Business & Logistics', true),
(188, 'Organizational Behavior & Change Management', 'ORGB', 'Education, Business & Logistics', true),
(189, 'Supply Chain Management & Strategic Sourcing', 'SCM', 'Education, Business & Logistics', true),
(190, 'Freight Transportation & Global Shipping', 'FRGT', 'Education, Business & Logistics', true),
(191, 'Warehouse Automation & Fulfillment', 'WHS', 'Education, Business & Logistics', true),
(192, 'Last-Mile Delivery & Urban Logistics', 'LMLOG', 'Education, Business & Logistics', true),
(193, 'E-Commerce Operations & Digital Merchandising', 'ECOM', 'Education, Business & Logistics', true),
(194, 'Retail Store Management & Merchandising', 'RETL', 'Education, Business & Logistics', true),
(195, 'Hospitality Management & Lodging', 'HOSP', 'Education, Business & Logistics', true),
(196, 'Restaurant & Food Service Operations', 'REST', 'Education, Business & Logistics', true),
(197, 'Customer Support & Service Operations', 'CSUP', 'Education, Business & Logistics', true),
(198, 'Facilities & Commercial Property Management', 'FACM', 'Education, Business & Logistics', true),
(199, 'Library & Information Science', 'LIBR', 'Education, Business & Logistics', true),
(200, 'Non-Profit & Philanthropic Governance', 'NPM', 'Education, Business & Logistics', true)
ON CONFLICT DO NOTHING;

-- ─────────────────────────────────────────────────────────────
-- 4. Advance sequence past highest inserted ID
-- ─────────────────────────────────────────────────────────────
SELECT setval('sectors_id_seq', (SELECT MAX(id) FROM sectors));

-- ─────────────────────────────────────────────────────────────
-- 5. Create sector_queries table
--    UNIQUE(sector_id, query_text) makes the table idempotent
--    for the embedding seed script.
-- ─────────────────────────────────────────────────────────────
CREATE TABLE IF NOT EXISTS sector_queries (
    id          SERIAL      PRIMARY KEY,
    sector_id   INT         NOT NULL REFERENCES sectors(id) ON DELETE CASCADE,
    query_text  TEXT        NOT NULL,
    embedding   vector(384),
    created_at  TIMESTAMPTZ NOT NULL DEFAULT now(),
    CONSTRAINT uq_sector_queries UNIQUE (sector_id, query_text)
);

-- ─────────────────────────────────────────────────────────────
-- 6. Index for fast per-sector lookups
-- ─────────────────────────────────────────────────────────────
CREATE INDEX IF NOT EXISTS idx_sector_queries_sector_id
    ON sector_queries (sector_id);

COMMIT;
