# SearchAI: 200-Sector Representative Queries Dataset (2,000 Queries)

> [!NOTE]
> This dataset contains exactly 2,000 unique representative queries (10 per sector across 200 unique sectors).
> It was designed for `BAAI/bge-small-en-v1.5` semantic embedding centroid generation and query classification.

## Dataset Metrics

| Metric | Value |
|:---|:---|
| **Total Sectors** | 200 |
| **Queries Per Sector** | Exactly 10 |
| **Total Representative Queries** | Exactly 2,000 |
| **Duplicate Queries** | 0 (100% Unique) |
| **Difficulty Distribution** | Balanced (Beginner, Intermediate, Advanced, Practical, Research) |

---

## Complete Sector Queries Roster

### Information Technology & Computer Science

#### Sector 1: General Technology & Consumer Electronics (`TECH`)
- **Inclusion**: Consumer tech devices, personal computers, smart home gadgets, and broad digital industry trends.
- **Exclusion**: Exclude specialized software engineering, neural network architectures, or low-level firmware (route to WEBD, AIML, EMB).
- **Queries**:
  1. best OLED gaming monitors under 500 dollars 2026
  2. how to setup Matter smart home hub with Apple and Google
  3. lithium battery degradation tips for laptops and smartphones
  4. consumer tech trends at CES 2026 smart home innovations
  5. troubleshooting Wi-Fi 7 mesh router connection drops
  6. wearable health tracking smart rings vs smartwatches comparison
  7. e-ink color tablet for digital note-taking review
  8. how does Qi2 wireless charging standard work on Android
  9. setup thunderbolt 4 docking station dual 4k displays
  10. future of consumer electronics and ambient computing devices

### Medicine, Healthcare & Life Sciences

#### Sector 2: General Medicine & Clinical Practice (`MED`)
- **Inclusion**: Primary healthcare delivery, outpatient clinical examinations, general patient diagnostics, and preventive medicine.
- **Exclusion**: Exclude specialized organ pathology or surgical subspecialties (route to CARD, ONC, NEUR, etc.).
- **Queries**:
  1. differential diagnosis for persistent adult fatigue and unexplained weight loss
  2. primary care guidelines for routine adult hypertension screening
  3. interpreting abnormal complete blood count CBC results in primary care
  4. managing seasonal allergic rhinitis non-sedating antihistamines protocol
  5. evidence based approach to annual preventive health checkup in adults
  6. clinical evaluation of acute lower back pain red flag indicators
  7. outpatient management of uncomplicated community acquired urinary tract infection
  8. guidelines for adult cholesterol lipid panel screening intervals
  9. approach to sudden onset acute headache in outpatient clinic triage
  10. managing mild iron deficiency anemia with oral supplements and dietary advice

### Information Technology & Computer Science

#### Sector 3: Artificial Intelligence & Machine Learning (`AIML`)
- **Inclusion**: Foundation models, neural network architectures, reinforcement learning, and predictive statistical algorithms.
- **Exclusion**: Exclude dedicated linguistic text processing or computer vision pipelines (route to NLP, CVIS).
- **Queries**:
  1. transformer architecture attention mechanism mathematical derivation
  2. reinforcement learning from human feedback RLHF implementation tutorial
  3. how to optimize LoRA fine-tuning hyperparameters for LLMs
  4. diffusion model noise schedule cosine vs linear comparison
  5. gradient clipping techniques for training deep neural networks
  6. state space models Mamba vs attention computational complexity
  7. contrastive representation learning CLIP architecture explained
  8. preventing catastrophic forgetting in continual learning models
  9. stochastic gradient descent with warmup and cosine decay schedule
  10. evaluating generative model hallucinations using benchmark datasets

#### Sector 4: Natural Language Processing & Speech (`NLP`)
- **Inclusion**: Computational natural language processing, transformer language models, automated tokenizers, text embeddings, and machine speech synthesis.
- **Exclusion**: Exclude theoretical human linguistic grammar theory, historical phonetic evolution, and sociolinguistic field research (route to LING).
- **Queries**:
  1. byte pair encoding BPE vs WordPiece tokenizer implementation
  2. how to fine-tune Whisper model for multilingual speech recognition
  3. semantic similarity search using dense sentence embeddings
  4. beam search decoding with repetition penalty in language models
  5. named entity recognition NER using spaCy and RoBERTa
  6. cross-lingual transfer learning for low resource languages
  7. CTC loss function derivation for acoustic speech-to-text
  8. prompt caching and KV cache compression in LLM inference
  9. evaluating machine translation BLEU vs chrF vs COMET scores
  10. text chunking strategies for retrieval augmented generation pipelines

#### Sector 5: Computer Vision & Visual Computing (`CVIS`)
- **Inclusion**: Foundational computer vision algorithms, optical image classification, neural object detection, video segmentation, and 3D visual reconstruction.
- **Exclusion**: Exclude agricultural farm management systems, crop vegetative index field scouting, and tractor guidance software (route to AGTK).
- **Queries**:
  1. YOLOv10 vs RT-DETR real-time object detection benchmark
  2. instance segmentation using Mask R-CNN and feature pyramid networks
  3. 3D Gaussian splatting vs NeRF for novel view synthesis
  4. optical flow estimation using RAFT deep learning model
  5. self-supervised vision transformers DINOv2 feature extraction
  6. how to calibrate stereo camera intrinsic and extrinsic parameters
  7. image super-resolution using generative adversarial networks ESRGAN
  8. visual question answering VQA multimodal models cross-attention layers
  9. multi-object tracking MOT using ByteTrack and Kalman filters
  10. semantic segmentation boundary loss for fine edge detection

#### Sector 6: Cloud Computing & Distributed Systems (`CLD`)
- **Inclusion**: Cloud infrastructure IaaS/PaaS, hypervisors, multi-region clustering, serverless runtimes, and centralized distributed systems.
- **Exclusion**: Exclude decentralized peer-to-peer consensus ledgers, cryptocurrency mining nodes, and smart contract execution runtimes (route to BCN).
- **Queries**:
  1. Kubernetes horizontal pod autoscaler HPA custom Prometheus metrics
  2. designing multi-region active-active database replication on AWS
  3. serverless cold start mitigation techniques in AWS Lambda
  4. Raft consensus protocol leader election and log replication explained
  5. Terraform infrastructure as code best practices for multi-tenant VPC
  6. distributed lock implementation using Redis Redlock algorithm
  7. optimizing cloud egress bandwidth costs across availability zones
  8. gRPC load balancing with Envoy proxy in Kubernetes service mesh
  9. event-driven architecture using Apache Kafka and cloud event streams
  10. high availability disaster recovery RTO and RPO architecture patterns

#### Sector 7: Cybersecurity & Cryptographic Engineering (`SEC`)
- **Inclusion**: Intrusion detection, zero-trust network access, penetration testing, vulnerability patching, and encryption primitives.
- **Exclusion**: Exclude legal privacy compliance statutes or purely theoretical number theory (route to CYBL, MATH).
- **Queries**:
  1. zero trust architecture implementation guidelines NIST SP 800-207
  2. mitigating memory corruption vulnerabilities using Rust and ASLR
  3. how to conduct external network penetration testing and port scanning
  4. elliptic curve cryptography secp256k1 vs ed25519 security
  5. detecting pass-the-hash and lateral movement in Active Directory
  6. web application security OWASP top 10 prevention strategies
  7. post-quantum cryptography lattice-based Kyber and Dilithium algorithms
  8. configuring mutual TLS authentication mTLS for internal microservices
  9. SOC 2 compliance technical security controls checklist
  10. malware reverse engineering analyzing packed Windows PE binaries

#### Sector 8: Database Systems & Data Storage (`DBMS`)
- **Inclusion**: Relational and NoSQL storage engines, ACID transactions, index optimization, and distributed key-value stores.
- **Exclusion**: Exclude executive KPI business intelligence dashboards or general cloud hosting (route to BINT, CLD).
- **Queries**:
  1. PostgreSQL B-tree index vs GiST index query performance comparison
  2. LSM-tree compaction strategies LevelDB vs RocksDB performance
  3. database ACID transactions and isolation levels dirty read prevention
  4. designing distributed database sharding keys for horizontal scaling
  5. optimizing slow SQL queries using EXPLAIN ANALYZE execution plans
  6. WAL write ahead logging and checkpoint recovery mechanisms
  7. vector database indexing HNSW vs IVF-Flat recall benchmarks
  8. distributed transaction coordination two-phase commit 2PC protocol
  9. database connection pooling pgbouncer vs HikariCP configuration
  10. columnar storage compression dictionary encoding vs run length encoding

#### Sector 9: DevOps & Site Reliability Engineering (`SRE`)
- **Inclusion**: CI/CD automated deployment pipelines, infrastructure-as-code, uptime monitoring, and container cluster operations.
- **Exclusion**: Exclude application-level UI coding or bare metal physical datacenter electrical wiring (route to WEBD, ELEC).
- **Queries**:
  1. calculating error budgets and defining SLOs and SLIs in SRE
  2. Prometheus alerting rules for high error rate and latency spikes
  3. implementing canary deployments using Argo Rollouts and Istio
  4. automated chaos engineering experiments using Chaos Mesh
  5. Docker multi-stage build optimization for minimal container image size
  6. distributed tracing sampling rate configuration in OpenTelemetry
  7. incident postmortem retrospective blameless culture template
  8. Grafana dashboard design for Golden Signals latency traffic errors saturation
  9. GitOps continuous deployment workflow using Flux and GitHub Actions
  10. Linux kernel cgroups v2 memory limits configuration for containers

#### Sector 10: Web Development & Frontend Architectures (`WEBD`)
- **Inclusion**: Client-side browser rendering, DOM manipulation, responsive web frameworks, single-page application state management, and CSS/HTML standards.
- **Exclusion**: Exclude native smartphone mobile SDKs or backend serverless infrastructure (route to MOB, CLD).
- **Queries**:
  1. React Server Components RSC streaming hydration performance benefits
  2. optimizing Core Web Vitals Largest Contentful Paint LCP and CLS
  3. CSS subgrid and container queries responsive layout architecture
  4. micro-frontends architecture with Webpack 5 module federation
  5. modern browser rendering pipeline DOM CSSOM layout paint compositing
  6. client-side state management Zustand vs Redux Toolkit comparison
  7. Web Workers offloading CPU-intensive calculations from main thread
  8. accessible web design WCAG 2.2 AA compliance checklist
  9. Vite build tool rollup code splitting and bundle analysis
  10. progressive web apps PWA service worker offline caching strategies

#### Sector 11: Mobile Application Engineering (`MOB`)
- **Inclusion**: Native iOS (Swift) and Android (Kotlin) development, cross-platform mobile frameworks, and smartphone app lifecycle.
- **Exclusion**: Exclude mobile cellular telecommunications network towers or desktop web browsers (route to NETW, WEBD).
- **Queries**:
  1. Flutter vs React Native cross-platform performance benchmark 2026
  2. iOS app background task execution limitations and BackgroundTasks framework
  3. Android Jetpack Compose state hoisting and recomposition optimization
  4. SwiftUI navigation architecture and deep linking best practices
  5. mobile offline-first database synchronization SQLite vs Realm
  6. memory leak detection in iOS apps using Xcode Instruments Leaks
  7. Android ProGuard and R8 bytecode shrinking and obfuscation rules
  8. in-app purchase receipt validation server-side verification guidelines
  9. mobile app battery consumption profiling CPU and network wake locks
  10. CI/CD automation for iOS and Android using Fastlane and App Store Connect

#### Sector 12: Quantum Computing & Information (`QBIT`)
- **Inclusion**: Quantum computing hardware (qubits, ion traps, superconducting circuits), quantum circuit gate compilation, quantum error correction algorithms, and quantum algorithms (Shor/Grover).
- **Exclusion**: Exclude fundamental subatomic particle physics, Standard Model particle decays, high-energy particle accelerators, and quantum field theory (route to PART).
- **Queries**:
  1. superconducting transmon qubits Josephson junction physics
  2. quantum error correction surface code distance-3 fault tolerance
  3. implementing Grover search algorithm in Qiskit quantum circuit
  4. ion trap quantum computers laser cooling and qubit fidelity
  5. quantum supremacy benchmarks random circuit sampling cross-entropy
  6. variational quantum eigensolver VQE for molecular ground state energy
  7. quantum decoherence T1 relaxation time and T2 dephasing measurements
  8. topological quantum computing Majorana zero modes braiding
  9. quantum compilation mapping logical qubits to physical coupling graph
  10. neutral atom quantum processors optical tweezer Rydberg states

#### Sector 13: Blockchain & Distributed Ledger Technology (`BCN`)
- **Inclusion**: Decentralized peer-to-peer ledger state machines, cryptographic consensus protocols (PoS/PoW), and smart contract execution runtimes.
- **Exclusion**: Exclude centralized cloud hosting, enterprise Kubernetes clustering, and serverless computing infrastructure (route to CLD).
- **Queries**:
  1. Ethereum Proof of Stake Casper FFG consensus mechanism explained
  2. zero-knowledge rollups zk-SNARKs vs optimistic rollups throughput
  3. Solidity smart contract reentrancy vulnerability audit checklist
  4. EVM Ethereum Virtual Machine opcode gas schedule and execution stack
  5. Solana proof of history consensus and Sealevel parallel runtime
  6. decentralized identity standards W3C DID and verifiable credentials
  7. account abstraction ERC-4337 smart contract wallet architecture
  8. cross-chain bridge security cryptographic threshold signature schemes
  9. MEV maximal extractable value searchers and private mempools
  10. Merkle Patricia Trie data structure in blockchain state storage

#### Sector 14: Embedded Systems & Low-Level Firmware (`EMB`)
- **Inclusion**: Bare-metal microcontroller C/C++ programming, device drivers, board support packages (BSP), RTOS kernels, and hardware register manipulation.
- **Exclusion**: Exclude multi-axis articulated robotic arms, robotic kinematics, and factory floor robot automation (route to ROB).
- **Queries**:
  1. STM32 ARM Cortex-M4 direct memory access DMA UART transmission
  2. FreeRTOS task scheduling priority inversion and mutex semaphores
  3. writing bare-metal GPIO and SPI device drivers in C
  4. microcontroller watchdog timer interrupt handling and brownout detection
  5. embedded firmware bootloader design for secure OTA updates
  6. debugging embedded microcontrollers with JTAG SWD and OpenOCD
  7. optimizing embedded C code for minimal flash memory footprint
  8. I2C bus clock stretching arbitration and pull-up resistor sizing
  9. hardware abstraction layer HAL vs register-level programming
  10. low-power sleep modes in ESP32 deep sleep wake-up sources

#### Sector 15: Internet of Things & Edge Devices (`IOT`)
- **Inclusion**: Connected smart edge devices, sensor data collection nodes, low-power mesh networking (Zigbee/LoRaWAN), and IoT device management.
- **Exclusion**: Exclude industrial heavy manufacturing robotics or telecom cellular core infrastructure (route to ROB, NETW).
- **Queries**:
  1. LoRaWAN gateway packet forwarder architecture and link budget
  2. MQTT vs CoAP protocol comparison for constrained IoT sensor networks
  3. edge AI inference running quantized TFLite models on microcontrollers
  4. provisioning large fleets of IoT devices using X.509 certificates
  5. Zigbee mesh network routing self-healing and device coordinator role
  6. IoT telemetry ingestion pipeline design handling millions of events
  7. over-the-air firmware updates for resource-constrained battery IoT devices
  8. smart sensor energy harvesting piezoelectric and ambient solar
  9. securing hardware root of trust in smart connected edge gateways
  10. environmental air and temperature monitoring wireless sensor node design

#### Sector 16: Computer Networking & Telecommunications (`NETW`)
- **Inclusion**: Network packet routing protocols (BGP/OSPF), TCP/IP socket transport, Ethernet switching, software-defined networking (SDN), and 5G cellular backhaul.
- **Exclusion**: Exclude physical laser physics, optical lens coatings, and optical fiber photonic wave propagation (route to OPTI).
- **Queries**:
  1. BGP border gateway protocol route reflectors and autonomous systems
  2. 5G standalone core network architecture user plane function UPF
  3. TCP congestion control algorithms BBR vs Cubic throughput comparison
  4. MPLS multi-protocol label switching traffic engineering RSVP-TE
  5. Wi-Fi 7 802.11be multi-link operation MLO latency reduction
  6. OpenFlow software-defined networking SDN controller architecture
  7. packet capturing and Wireshark TCP handshake retransmission analysis
  8. IPv6 transition mechanisms dual stack vs NAT64 and DNS64
  9. carrier-grade NAT CGNAT scalability and connection tracking limits
  10. DWDM dense wavelength division multiplexing optical telecommunications

#### Sector 17: Compilers & Programming Language Design (`COMP`)
- **Inclusion**: Lexical analysis, Abstract Syntax Tree generation, intermediate representations (LLVM), JIT compilation, and type systems.
- **Exclusion**: Exclude standard application software writing or general software tutorials (route to WEBD, TECH).
- **Queries**:
  1. LLVM intermediate representation IR optimization passes tutorial
  2. building recursive descent parser with Pratt parsing for expressions
  3. static single assignment SSA form dominance frontiers construction
  4. garbage collection algorithms generational mark-sweep vs reference counting
  5. JIT compilation register allocation linear scan vs graph coloring
  6. type inference algorithm Hindley-Milner type system implementation
  7. lexical analysis using flex vs hand-written scanner in C++
  8. tail call optimization elimination in functional programming languages
  9. abstract syntax tree AST tree walking interpreter design
  10. Rust borrow checker lifetime analysis static analysis design

#### Sector 18: High-Performance Computing & Supercomputing (`HPC`)
- **Inclusion**: MPI/OpenMP parallel execution, supercomputer interconnects, multi-GPU compute scaling, and petascale scientific simulations.
- **Exclusion**: Exclude routine web cloud hosting or small desktop multithreading (route to CLD, WEBD).
- **Queries**:
  1. MPI non-blocking point-to-point communication and collective operations
  2. CUDA shared memory bank conflicts optimization in GPU kernels
  3. Slurm workload manager job scheduling configuration for supercomputers
  4. parallel file systems Lustre vs GPFS throughput benchmarks
  5. OpenMP loop scheduling dynamic vs guided for irregular workloads
  6. InfiniBand HDR vs NDR network fabric latency in compute clusters
  7. benchmarking supercomputer Linpack HPL performance and efficiency
  8. NUMA non-uniform memory access node affinity optimization in Linux
  9. stencil computations parallelization for partial differential equations
  10. petascale MPI parallel simulation scaling across thousands of GPU compute nodes

#### Sector 19: Spatial Computing & Virtual Reality (`ARVR`)
- **Inclusion**: Head-mounted display rendering, inside-out 6DOF tracking, stereoscopic projection, and augmented reality optical passthrough.
- **Exclusion**: Exclude traditional 2D computer vision or flat video streaming (route to CVIS, WEBD).
- **Queries**:
  1. optical see-through waveguide displays in augmented reality glasses
  2. inside-out 6DOF positional tracking using visual inertial odometry VIO
  3. foveated rendering using eye tracking hardware for VR headsets
  4. OpenXR standard cross-platform spatial app development tutorial
  5. latency reduction motion-to-photon under 20ms in virtual reality
  6. spatial audio HRTF head-related transfer function 3D sound spatialization
  7. hand tracking gesture recognition using deep learning cameras
  8. haptic feedback actuator integration in VR controller design
  9. passthrough distortion correction and stereo depth estimation
  10. asynchronous time warp ATW and space warp in VR rendering pipelines

#### Sector 20: Game Engine Development & Graphics Runtimes (`GAME`)
- **Inclusion**: Real-time 3D rendering pipelines, GPU vertex/fragment shaders, rigid-body physics engines, and game scene graphs.
- **Exclusion**: Exclude game storyline writing, character dialogue, or creative game balance design (route to GMDN).
- **Queries**:
  1. Vulkan graphics API command buffer submission and pipeline barriers
  2. real-time physically based rendering PBR Cook-Torrance BRDF shading
  3. frustum culling and occlusion culling algorithms in 3D game engines
  4. implementing continuous collision detection CCD in physics engines
  5. spatial partitioning octree vs BVH bounding volume hierarchy performance
  6. HLSL/GLSL compute shaders for GPU particle systems simulation
  7. game entity component system ECS data-oriented design patterns
  8. skeletal animation matrix palette skinning on the vertex shader
  9. cascaded shadow maps CSM implementation and shadow acne reduction
  10. game audio engine DSP spatial reverberation real-time integration

#### Sector 21: Data Warehousing & Business Intelligence (`BINT`)
- **Inclusion**: Enterprise data warehouse architectures (Kimball/Inmon), star/snowflake dimensional schemas, ETL/ELT pipelines, business intelligence reporting, and executive KPI analytics dashboards.
- **Exclusion**: Exclude mathematical probability theory, formal statistical hypothesis testing, and transactional ACID database engines (route to STAT, DBMS).
- **Queries**:
  1. Kimball dimensional modeling star schema vs snowflake schema design
  2. slowly changing dimensions SCD Type 2 implementation in dbt SQL
  3. data lakehouse architecture delta lake vs apache iceberg table formats
  4. optimizing BI dashboard refresh speed with partitioned columnar tables
  5. designing automated ETL pipelines using Apache Airflow and dbt
  6. data modeling for customer churn and executive KPI reporting
  7. change data capture CDC with Debezium from transactional databases
  8. semantic layer metrics store integration with Power BI and Looker
  9. enterprise data warehouse disaster recovery and cross-region backups
  10. governance and data lineage tracking in enterprise analytics stacks

#### Sector 22: API Engineering & Microservices Architecture (`API`)
- **Inclusion**: RESTful endpoints, gRPC/Protobuf protocols, API gateways, rate limiting, and service mesh inter-service communication.
- **Exclusion**: Exclude frontend user interface rendering or database query planning (route to WEBD, DBMS).
- **Queries**:
  1. designing RESTful APIs following OpenAPI 3.1 specification best practices
  2. gRPC vs REST performance benchmark in high-throughput microservices
  3. token bucket vs leaky bucket API rate limiting algorithms in Redis
  4. microservices saga pattern for distributed transaction management
  5. API gateway routing circuit breaker pattern with Netflix Hystrix/Resilience4j
  6. versioning REST APIs URI path vs header versioning tradeoffs
  7. webhook delivery architecture with exponential backoff retry queue
  8. securing microservices with OAuth 2.0 JWT bearer token validation
  9. backward compatible Protobuf schema evolution rules for gRPC
  10. GraphQL schema federation uniting multiple microservice backends

### Medicine, Healthcare & Life Sciences

#### Sector 23: Cardiology & Vascular Medicine (`CARD`)
- **Inclusion**: Heart disease diagnostics, cardiac arrhythmias, arterial hypertension, electrocardiography, and catheter interventions.
- **Exclusion**: Exclude surgical anesthesia or respiratory pulmonary mechanics (route to ANES, PULM).
- **Queries**:
  1. acute coronary syndrome STEMI vs NSTEMI clinical management guidelines
  2. interpreting electrocardiogram ECG findings in ventricular tachycardia vs SVT
  3. heart failure with reduced ejection fraction HFrEF quadruple medical therapy
  4. atrial fibrillation stroke prevention anticoagulation CHA2DS2-VASc score
  5. catheter directed aortic valve replacement TAVR indications and outcomes
  6. management of resistant hypertension with mineralocorticoid receptor antagonists
  7. cardiac biomarker troponin elevation dynamics in acute myocardial infarction
  8. echocardiographic assessment of mitral valve regurgitation severity
  9. deep vein thrombosis DVT diagnostic ultrasound criteria and DOAC protocol
  10. coronary artery calcium score interpretation for cardiovascular risk stratification

#### Sector 24: Clinical Oncology & Cancer Biology (`ONC`)
- **Inclusion**: Malignant neoplasm staging, chemotherapy protocols, radiation oncology, immunotherapy, and tumor histology.
- **Exclusion**: Exclude non-oncological skin lesions or general cellular mitosis research (route to DERM, CELL).
- **Queries**:
  1. TNM staging classification system in non-small cell lung cancer NSCLC
  2. immune checkpoint inhibitors PD-1 PD-L1 adverse effects management
  3. adjuvant chemotherapy regimens in early stage triple negative breast cancer
  4. targeted therapies for metastatic colorectal cancer with KRAS mutations
  5. radiation therapy fractionation schedules in localized prostate cancer
  6. management of chemotherapy induced febrile neutropenia in hospital setting
  7. chimeric antigen receptor CAR-T cell therapy in refractory B-cell lymphoma
  8. liquid biopsy circulating tumor DNA ctDNA monitoring for minimal residual disease
  9. neoadjuvant chemoradiotherapy in locally advanced esophageal adenocarcinoma
  10. palliative symptom control and opioid titration for advanced cancer pain

#### Sector 25: Neurology & Neurological Disorders (`NEUR`)
- **Inclusion**: Central and peripheral nervous system pathology, stroke management, epilepsy, and neurodegenerative disorders (Alzheimer's/Parkinson's).
- **Exclusion**: Exclude behavioral mood disorders, psychotherapy, or psychiatric drugs (route to PSYC).
- **Queries**:
  1. acute ischemic stroke intravenous thrombolysis tPA eligibility time window
  2. mechanisms of dopaminergic neuronal degeneration in Parkinson disease
  3. disease modifying therapies in relapsing remitting multiple sclerosis RRMS
  4. diagnostic criteria for Alzheimer disease CSF and plasma amyloid biomarkers
  5. electroencephalogram EEG spike and wave patterns in generalized epilepsy
  6. amyotrophic lateral sclerosis ALS clinical presentation and motor neuron signs
  7. managing acute cluster headache attack with high flow oxygen and triptans
  8. myasthenia gravis diagnostic anti-AChR antibody testing and tensilon test
  9. normal pressure hydrocephalus NPH triad symptoms and lumbar tap test
  10. peripheral neuropathy clinical evaluation diabetic vs autoimmune etiologies

#### Sector 26: Immunology & Allergy (`IMM`)
- **Inclusion**: Autoimmune disease mechanisms, immunoglobulin pathways, severe anaphylactic allergies, and mast cell activation.
- **Exclusion**: Exclude general epidemic infection spread modeling or respiratory lung conditions (route to EPID, PULM).
- **Queries**:
  1. systemic lupus erythematosus SLE ACR/EULAR diagnostic classification criteria
  2. anaphylaxis emergency protocol intramuscular epinephrine dosing and monitoring
  3. complement cascade activation pathways classical lectin and alternative
  4. severe combined immunodeficiency SCID newborn screening with TRECs
  5. mechanisms of regulatory T cell Treg suppression in immune tolerance
  6. mast cell activation syndrome MCAS diagnostic serum tryptase criteria
  7. allergen specific immunotherapy sublingual vs subcutaneous efficacy
  8. autoantibody testing antinuclear antibodies ANA patterns and clinical correlation
  9. hereditary angioedema C1 esterase inhibitor deficiency diagnosis and treatment
  10. type I vs type IV hypersensitivity reaction mechanisms and cellular mediators

#### Sector 27: Endocrinology & Metabolic Disorders (`ENDO`)
- **Inclusion**: Insulin resistance, diabetes management, thyroid nodules, pituitary hormonal axes, and metabolic syndrome.
- **Exclusion**: Exclude general dietary meal planning or gastrointestinal digestive ulcers (route to NUTR, GAST).
- **Queries**:
  1. management of diabetic ketoacidosis DKA fluid resuscitation and insulin protocol
  2. thyroid nodule ultrasound evaluation TIRADS classification and biopsy criteria
  3. Cushing syndrome screening 24-hour urinary free cortisol vs dexamethasone test
  4. primary hyperparathyroidism hypercalcemia laboratory workup and parathyroidectomy
  5. GLP-1 receptor agonists vs SGLT2 inhibitors cardiovascular and renal benefits
  6. Addison disease adrenal crisis hydrocortisone emergency replacement protocol
  7. polycystic ovary syndrome PCOS Rotterdam diagnostic criteria and management
  8. acromegaly diagnostic confirmation serum IGF-1 and oral glucose tolerance test
  9. osteoporosis screening DEXA T-score interpretation and bisphosphonate therapy
  10. hashimoto thyroiditis levothyroxine dose titration based on serum TSH

#### Sector 28: Gastroenterology & Hepatology (`GAST`)
- **Inclusion**: Esophageal reflux, inflammatory bowel disease, cirrhosis of the liver, pancreatitis, and diagnostic endoscopy.
- **Exclusion**: Exclude endocrine diabetes or clinical nutritional guidelines (route to ENDO, NUTR).
- **Queries**:
  1. cirrhosis complications hepatic encephalopathy lactulose and rifaximin treatment
  2. ulcerative colitis vs Crohn disease endoscopic and histological features
  3. acute pancreatitis Atlanta classification severity assessment and fluid therapy
  4. celiac disease serological testing anti-tTG IgA and duodenal biopsy findings
  5. gastroesophageal reflux disease GERD proton pump inhibitor refractory workup
  6. evaluation of elevated liver enzymes ALT AST alkaline phosphatase patterns
  7. management of bleeding esophageal varices band ligation and octreotide
  8. colon cancer screening guidelines colonoscopy polyp surveillance intervals
  9. nonalcoholic steatohepatitis NASH staging and pharmacological therapy
  10. Clostridioides difficile infection recurrent episode treatment with fidaxomicin

#### Sector 29: Pulmonology & Respiratory Care (`PULM`)
- **Inclusion**: Chronic obstructive pulmonary disease (COPD), bronchial asthma, pulmonary fibrosis, and mechanical ventilator support.
- **Exclusion**: Exclude ambient atmospheric emissions or surgical cardiac bypass (route to AIRQ, CARD).
- **Queries**:
  1. Global Initiative for Chronic Obstructive Lung Disease GOLD COPD staging guidelines
  2. mechanical ventilation ARDS Berlin definition low tidal volume lung protective protocol
  3. idiopathic pulmonary fibrosis IPF high resolution CT HRCT honeycombing pattern
  4. stepwise pharmacological therapy for persistent asthma in adults GINA guidelines
  5. pulmonary embolism diagnostic workup Wells score D-dimer and CT pulmonary angiogram
  6. pulmonary arterial hypertension diagnostic right heart catheterization hemodynamic criteria
  7. interpreting pulmonary function tests PFTs obstructive vs restrictive patterns
  8. obstructive sleep apnea polysomnography apnea-hypopnea index AHI and CPAP titration
  9. pleural effusion evaluation Light criteria exudative vs transudative fluid
  10. interstitial lung disease associated with systemic sclerosis treatment options

#### Sector 30: Nephrology & Urology (`NEPH`)
- **Inclusion**: Renal glomerulonephritis, hemodialysis filtration, urinary tract pathology, and kidney stone management.
- **Exclusion**: Exclude systemic vascular hypertension without renal focus (route to CARD).
- **Queries**:
  1. KDIGO clinical practice guidelines for acute kidney injury AKI staging
  2. hemodialysis vascular access arteriovenous fistula AVF vs graft maturation
  3. nephrotic syndrome vs nephritic syndrome urinalysis protein and sediment findings
  4. chronic kidney disease CKD progression slowing with ACEi ARB and SGLT2i
  5. evaluation of microscopic hematuria in adults urological malignancy risk
  6. kidney transplantation immunological crossmatching and tacrolimus immunosuppression
  7. renal tubular acidosis RTA Type 1 vs Type 2 urine anion gap interpretation
  8. hyperkalemia emergency management calcium gluconate and insulin-glucose shift
  9. benign prostatic hyperplasia BPH medical management alpha blockers and 5-ARIs
  10. nephrolithiasis kidney stone composition 24-hour urine metabolic evaluation

#### Sector 31: Dermatology & Cutaneous Biology (`DERM`)
- **Inclusion**: Skin rashes, psoriasis, eczema, melanoma excisions, and topical dermatological formulations.
- **Exclusion**: Exclude cosmetic fashion apparel or deep surgical trauma (route to FASH, SURG).
- **Queries**:
  1. dermoscopy ABCDE criteria for early melanoma detection and excisional biopsy
  2. atopic dermatitis topical calcineurin inhibitors vs corticosteroid potency
  3. psoriasis vulgaris biologic therapies anti-IL-17 and anti-IL-23 efficacy
  4. bullous pemphigoid vs pemphigus vulgaris direct immunofluorescence patterns
  5. acne vulgaris stepwise treatment topical retinoids oral isotretinoin guidelines
  6. alopecia areata diagnostic trichoscopy findings and intralesional triamcinolone
  7. cutaneous squamous cell carcinoma Mohs micrographic surgery indications
  8. drug induced skin eruptions erythema multiforme vs Stevens-Johnson syndrome
  9. rosacea clinical subtypes and topical ivermectin vs brimonidine therapy
  10. dermatopathology histopathology of lichen planus interface dermatitis

#### Sector 32: Orthopedics & Sports Medicine (`ORTH`)
- **Inclusion**: Bone fractures, total joint replacements (hip/knee arthroplasty), ligament repairs, and musculoskeletal biomechanics.
- **Exclusion**: Exclude brain-related motor nerve degeneration (route to NEUR).
- **Queries**:
  1. anterior cruciate ligament ACL reconstruction graft choices bone-patellar vs hamstring
  2. total knee arthroplasty mechanical alignment vs kinematic alignment outcomes
  3. rotator cuff tendon tear repair arthroscopic surgical indications and rehabilitation
  4. lumbar disc herniation radiculopathy conservative therapy vs microdiscectomy
  5. fracture nonunion hypertrophic vs atrophic diagnostic workup and bone grafting
  6. pediatric Salter-Harris growth plate fracture classification and reduction
  7. management of carpal tunnel syndrome nerve conduction study and open release
  8. Achilles tendon acute rupture surgical repair vs functional non-operative bracing
  9. hip osteoarthritis Harris hip score and total hip replacement surgical approach
  10. glenohumeral shoulder instability Bankart lesion and Latarjet procedure

#### Sector 33: Pediatrics & Neonatology (`PEDS`)
- **Inclusion**: Infant incubator neonatal care, childhood growth milestones, pediatric dosing, and congenital infant disorders.
- **Exclusion**: Exclude adult prenatal maternal labor delivery or school educational curriculum (route to OBGY, K12E).
- **Queries**:
  1. neonatal resuscitation program NRP algorithm positive pressure ventilation guidelines
  2. infant developmental milestones 6-month and 12-month screening red flags
  3. pediatric febrile seizure initial clinical assessment and recurrence risk counseling
  4. management of respiratory syncytial virus RSV bronchiolitis in hospitalized infants
  5. neonatal hyperbilirubinemia phototherapy threshold nomograms Bhutani curves
  6. pediatric dehydration assessment clinical score and oral rehydration therapy
  7. congenital heart disease screening neonatal pulse oximetry protocols
  8. pediatric asthma exacerbation emergency management nebulized albuterol and steroids
  9. evaluation of failure to thrive FTT caloric intake and metabolic investigations
  10. type 1 diabetes presentation in young children diabetic ketoacidosis recognition

#### Sector 34: Obstetrics & Gynecology (`OBGY`)
- **Inclusion**: Pregnancy labor management, maternal-fetal ultrasound, cervical health, ovarian pathologies, and fertility care.
- **Exclusion**: Exclude post-birth infant medical care (route to PEDS).
- **Queries**:
  1. prenatal non-invasive prenatal testing NIPT cell-free DNA aneuploidy screening
  2. preeclampsia diagnostic criteria hypertension with proteinuria and magnesium sulfate
  3. abnormal uterine bleeding FIGO PALM-COEIN classification system
  4. management of postpartum hemorrhage Bakri balloon tamponade and uterotonics
  5. cervical cancer screening guidelines HPV DNA testing and Pap smear co-testing
  6. in vitro fertilization IVF ovarian stimulation protocols and antagonist cycles
  7. ectopic pregnancy ultrasound diagnosis and methotrexate medical management criteria
  8. endometriosis surgical laparoscopy staging and hormonal suppression therapy
  9. fetal heart rate electronic monitoring intrapartum category I II III interpretation
  10. management of preterm premature rupture of membranes PPROM latency antibiotics

#### Sector 35: Psychiatry & Clinical Psychology (`PSYC`)
- **Inclusion**: DSM-5 diagnostic criteria, major depression, bipolar disorder, psychiatric medications, and psychotherapy modalities.
- **Exclusion**: Exclude physical brain structural lesions or workplace organizational culture (route to NEUR, ORGB).
- **Queries**:
  1. major depressive disorder treatment resistant depression augmentation with lithium
  2. bipolar I disorder acute mania management with atypical antipsychotics and mood stabilizers
  3. schizophrenia negative vs positive symptoms mechanism and dopamine D2 pathways
  4. cognitive behavioral therapy CBT protocols for generalized anxiety disorder
  5. post-traumatic stress disorder PTSD prolonged exposure therapy and EMDR
  6. ADHD assessment in adults clinical rating scales and stimulant medication titration
  7. selective serotonin reuptake inhibitors SSRI discontinuation syndrome management
  8. obsessive-compulsive disorder OCD exposure and response prevention ERP protocol
  9. anorexia nervosa inpatient refeeding syndrome prevention and phosphorus monitoring
  10. borderline personality disorder dialectical behavior therapy DBT core skills

#### Sector 36: Pharmacology & Pharmaceutical Sciences (`PHAR`)
- **Inclusion**: Drug receptor binding, pharmacokinetics (ADME), clinical trial phases, and pharmaceutical formulation chemistry.
- **Exclusion**: Exclude clinical bedside nursing or hospital administrative billing (route to MED, HINF).
- **Queries**:
  1. pharmacokinetics absorption distribution metabolism excretion ADME modeling
  2. cytochrome P450 CYP3A4 enzyme inhibition and drug-drug interaction mechanisms
  3. receptor pharmacology agonists antagonists and allosteric modulators dose-response
  4. clinical trial phases Phase I dose escalation to Phase III randomized controlled trials
  5. liposome nanoparticle drug delivery formulation for mRNA and oncology drugs
  6. therapeutic drug monitoring TDM vancomycin AUC/MIC ratio dosing guidelines
  7. biologics vs small molecule drugs stability immunogenicity and half-life
  8. monoclonal antibody humanization techniques and Fc receptor engineering
  9. pharmacodynamics Hill equation and receptor occupancy vs physiological effect
  10. bioequivalence testing generic drug formulation Cmax and AUC confidence intervals

#### Sector 37: Genomics & Personalized Medicine (`GENO`)
- **Inclusion**: Human clinical genetics, personalized patient medicine, CRISPR therapeutic targeting, clinical variant interpretation, and pharmacogenomics.
- **Exclusion**: Exclude macro-scale species evolution, phylogenetic fossil cladistics, and non-human population allele frequencies (route to EVOL).
- **Queries**:
  1. whole exome sequencing WES variant annotation and ACMG classification guidelines
  2. CRISPR-Cas9 guide RNA design and off-target cleavage reduction strategies
  3. pharmacogenomic testing for TPMT and DPYD prior to thiopurine and 5-FU therapy
  4. polygenic risk scores PRS calculation methodologies and clinical utility
  5. BRCA1 and BRCA2 pathogenic variants risk reducing surgery and PARP inhibitors
  6. somatic vs germline mutations next generation sequencing cancer profiling
  7. single-cell RNA sequencing scRNA-seq cell clustering and marker gene discovery
  8. long-read sequencing Oxford Nanopore vs PacBio HiFi structural variant detection
  9. circulating cell-free DNA cfDNA methylation patterns for multi-cancer early detection
  10. gene therapy delivery adeno-associated virus AAV capsid engineering and tropism

#### Sector 38: Medical Imaging & Diagnostic Radiology (`RAD`)
- **Inclusion**: X-ray radiography, computed tomography (CT), magnetic resonance imaging (MRI), and diagnostic ultrasound interpretation.
- **Exclusion**: Exclude industrial non-destructive material testing or radiation oncology therapy (route to METR, ONC).
- **Queries**:
  1. computed tomography CT imaging radiation dose optimization iterative reconstruction
  2. magnetic resonance imaging MRI T1 T2 FLAIR sequence physics and signal contrasts
  3. interpretation of acute non-contrast head CT in suspected intracranial hemorrhage
  4. contrast induced nephropathy prevention protocols in iodinated contrast CT scans
  5. ultrasound Doppler assessment of internal carotid artery stenosis peak systolic velocity
  6. BI-RADS breast ultrasound and mammography imaging classification categories
  7. musculoskeletal MRI evaluation of knee meniscus tears sensitivity and specificity
  8. positron emission tomography PET-CT 18F-FDG standardized uptake value SUV in oncology
  9. abdominal CT scan diagnostic signs of acute mechanical bowel obstruction
  10. spine MRI interpretation disc herniation versus spinal canal stenosis

#### Sector 39: Epidemiology & Global Public Health (`EPID`)
- **Inclusion**: Infectious disease R0 reproduction modeling, pandemic containment measures, contact tracing, and community vaccination programs.
- **Exclusion**: Exclude individual one-on-one doctor-patient consultations (route to MED).
- **Queries**:
  1. calculating basic reproduction number R0 and effective reproduction number Rt
  2. case-control vs cohort study design relative risk vs odds ratio calculation
  3. pandemic contact tracing mathematical compartmental SIR and SEIR models
  4. evaluating herd immunity thresholds based on vaccine efficacy and pathogen transmissibility
  5. DALYs disability-adjusted life years calculation methodology for global disease burden
  6. investigating foodborne illness outbreaks retrospective cohort study and attack rates
  7. selection bias and confounding in observational epidemiological studies matching
  8. public health surveillance wastewater epidemiology for community viral load tracking
  9. measuring social determinants of health and health equity disparities
  10. meta-analysis heterogeneity assessment I-squared statistic and funnel plot asymmetry

#### Sector 40: Biomedical Engineering & Prosthetics (`BMED`)
- **Inclusion**: Biocompatible surgical implants, bionic prosthetics, cardiac pacemakers, and bedside biosensor hardware.
- **Exclusion**: Exclude basic software electronic health records or industrial factory automation (route to HINF, ROB).
- **Queries**:
  1. microprocessor controlled knee prosthesis stance and swing phase sensor tuning
  2. biocompatibility testing of titanium medical implants ISO 10993 cytotoxicity standards
  3. neural interface electrode arrays recording electromyography EMG signals for bionic hands
  4. hemodialyzer hollow fiber membrane design shear stress and clearance efficiency
  5. cardiac pacemaker dual chamber sensing algorithms and lead fixation mechanics
  6. 3D bioprinting hydrogel scaffolds cell viability for tissue engineered cartilage
  7. continuous glucose monitoring CGM electrochemical enzymatic biosensor design
  8. microfluidic lab-on-a-chip organ-on-chip device fabrication and perfusion
  9. mechanical heart valve hemodynamic shear stress vs bioprosthetic valve calcification
  10. implantable intracranial pressure ICP sensor wireless telemetry integration

#### Sector 41: Health Informatics & Telemedicine (`HINF`)
- **Inclusion**: Electronic health record (EHR) systems, HL7 FHIR interoperability, telehealth video consultation platforms, and clinical data governance.
- **Exclusion**: Exclude physical diagnostic radiology equipment or pharmacological lab testing (route to RAD, PHAR).
- **Queries**:
  1. HL7 FHIR standard resource modeling Patient Observation and Encounter schemas
  2. electronic health records EHR clinical decision support CDS rule engine integration
  3. HIPAA security rule technical safeguards for transmitting protected health information PHI
  4. telehealth platform WebRTC video latency and remote patient vital signs capture
  5. SNOMED CT vs ICD-10 medical ontology terminology mapping and normalization
  6. hospital information system HIS PACS integration using DICOM communication protocols
  7. interoperability between Epic and Cerner EHR platforms using SMART on FHIR
  8. clinical data warehouse extraction using OMOP common data model CDM
  9. natural language processing for unstructured physician clinical progress notes
  10. evaluating physician EHR documentation burnout and ambient AI clinical scribes

#### Sector 42: Anesthesiology & Surgical Critical Care (`ANES`)
- **Inclusion**: Inhalation general anesthesia, spinal nerve blocks, intraoperative vitals monitoring, and post-surgical ICU resuscitation.
- **Exclusion**: Exclude elective outpatient primary care visits (route to MED).
- **Queries**:
  1. difficult airway management algorithm video laryngoscopy and awake fiberoptic intubation
  2. inhalational anesthetics minimum alveolar concentration MAC and blood-gas partition
  3. ultrasound guided peripheral nerve blocks femoral and interscalene technique
  4. post-operative nausea and vomiting PONV Apfel score and multimodal prophylaxis
  5. malignant hyperthermia crisis protocol dantrolene dosing and trigger cessation
  6. intraoperative bispectral index BIS monitoring depth of anesthesia titration
  7. ICU hemodynamic shock management septic shock vasopressor norepinephrine dosing
  8. resuscitative fluid choices crystalloids vs colloids in severe traumatic hemorrhage
  9. epidural anesthesia labor analgesia technique catheter placement and test dose
  10. rapid sequence induction RSI indications cricoid pressure and paralytic selection

### Engineering & Physical Infrastructure

#### Sector 43: Civil & Structural Engineering (`CIVL`)
- **Inclusion**: Structural load-bearing mechanics, reinforced concrete structures, steel bridge structural integrity, seismic structural resistance, and foundation engineering.
- **Exclusion**: Exclude traffic signal timing, railway transit routing operations, and highway transportation network planning (route to TRAN).
- **Queries**:
  1. reinforced concrete beam shear design ACI 318 stirrup spacing calculation
  2. finite element structural analysis of cable-stayed bridge aerodynamic wind load
  3. seismic base isolation elastomeric bearing pads design response spectrum
  4. steel moment-resisting frame pre-qualified bolted connection design AISC 358
  5. calculating dead and live load combinations for multi-story commercial buildings
  6. prestressed post-tensioned concrete slab tendon friction loss calculations
  7. retaining wall stability analysis overturning sliding and bearing capacity factor of safety
  8. structural health monitoring using fiber optic strain gauges on highway bridges
  9. wind tunnel pressure coefficient testing on high-rise building facades
  10. fatigue life assessment of welded steel truss joints under cyclic traffic loads

#### Sector 44: Mechanical Engineering & Machine Design (`MECH`)
- **Inclusion**: Kinematic gear linkages, mechanical stress fatigue, thermal machine dynamics, and industrial transmission systems.
- **Exclusion**: Exclude robotic controller software code or pure chemical fluid processing (route to ROB, CHEME).
- **Queries**:
  1. spur gear tooth bending stress Lewis formula and AGMA contact stress calculation
  2. finite element stress analysis of pressurized thick-walled cylinder Lamé equations
  3. shaft torsional critical speed and whirling frequency calculation
  4. Goodman diagram for fatigue endurance limit under alternating tensile stress
  5. hydrodynamic journal bearing oil film thickness and Sommerfeld number calculation
  6. planetary epicyclic gearbox gear ratio and torque distribution analysis
  7. vibration isolation spring and damper transmissibility ratio calculation
  8. machine tolerance stack-up analysis worst-case vs root-sum-square RSS
  9. design of helical compression springs coil surge and active coil sizing
  10. finite element thermal stress simulation in high-temperature engine pistons

#### Sector 45: Electrical Power Systems & High-Voltage Grid (`ELEC`)
- **Inclusion**: High-voltage electrical power generation, physical step-up/step-down transformers, heavy switchgear, physical transmission lines, and bulk grid phase stability.
- **Exclusion**: Exclude digital consumer smart metering, automated demand-response software, dynamic pricing algorithms, and battery cell electrochemistry (route to SGRD, BATT).
- **Queries**:
  1. high-voltage AC transmission line corona loss calculation and conductor bundling
  2. substation three-phase power transformer differential relay protection settings
  3. short circuit fault current calculation symmetrical components method IEEE 141
  4. gas-insulated switchgear GIS SF6 alternative insulating gases performance
  5. transmission line surge impedance loading SIL and shunt reactor compensation
  6. power system transient stability analysis swing equation equal area criterion
  7. insulation coordination lightning impulse withstand voltage BIL testing
  8. synchronous generator reactive power capability curve excitation limits
  9. arc flash hazard analysis NFPA 70E incident energy and boundary calculations
  10. high-voltage direct current HVDC voltage source converter VSC interconnect design

#### Sector 46: Aerospace & Aeronautical Engineering (`AERO`)
- **Inclusion**: Aerodynamic airfoil lift-drag modeling, aircraft airframe structures, jet turbofan engines, and avionics guidance systems.
- **Exclusion**: Exclude space legal treaties or land-based railway vehicle systems (route to SPAC, TRAN).
- **Queries**:
  1. NACA 4-digit airfoil lift and drag coefficient polar curve at transonic Mach
  2. supersonic shock wave boundary layer interaction on aircraft swept wings
  3. turbofan engine thermodynamic Brayton cycle bypass ratio and thrust calculation
  4. aircraft longitudinal static stability neutral point and center of gravity limits
  5. carbon fiber composite fuselage skin-stringer buckling analysis under compression
  6. satellite orbital mechanics Hohmann transfer delta-v trajectory calculation
  7. hypersonic re-entry vehicle thermal protection system ablative tile heat flux
  8. fly-by-wire flight control laws pitch rate command and stability augmentation
  9. computational fluid dynamics CFD mesh convergence on delta wing vortex breakdown
  10. rocket nozzle de Laval throat expansion ratio and specific impulse Isp calculation

#### Sector 47: Automotive Engineering & Vehicle Systems (`AUTO`)
- **Inclusion**: Automobile chassis dynamics, EV electric drivetrains, braking systems (ABS), and internal combustion engine calibration.
- **Exclusion**: Exclude highway civil paving or general commercial freight dispatching (route to TRAN, FRGT).
- **Queries**:
  1. electric vehicle EV dual-motor torque vectoring and electronic differential control
  2. automotive multi-link suspension kinematic roll center and camber gain analysis
  3. anti-lock braking system ABS slip ratio threshold and wheel speed deceleration algorithm
  4. internal combustion engine Miller cycle intake valve timing and thermal efficiency
  5. crashworthiness finite element simulation frontal impact crumple zone deformation
  6. automotive CAN bus message arbitration baud rate and frame latency analysis
  7. tire Pacejka Magic Formula lateral force vs slip angle cornering stiffness
  8. thermal runaway propagation prevention in modular EV battery pack enclosures
  9. automotive active aerodynamic diffuser and rear wing downforce drag tradeoff
  10. electronic power steering EPS torque sensor calibration and return-to-center damping

#### Sector 48: Robotics & Industrial Automation (`ROB`)
- **Inclusion**: Articulated robotic manipulators, inverse kinematics algorithms, industrial PLC factory automation, mobile rovers, and robotic end-effectors.
- **Exclusion**: Exclude general microcontroller firmware programming, standalone device drivers, and non-robotic embedded systems (route to EMB).
- **Queries**:
  1. 6-DOF articulated robotic arm Denavit-Hartenberg DH parameters forward kinematics
  2. inverse kinematics analytical solution vs numerical Jacobian pseudoinverse method
  3. PLC ladder logic programming for automated packaging conveyor machine sequence
  4. robot motion trajectory planning quintic polynomial joint velocity and jerk profiles
  5. industrial robot vacuum gripper vs servo mechanical end-effector sizing
  6. autonomous mobile robot AMR SLAM lidar localization and path planning A*
  7. cobot collaborative robot ISO 10218 safety speed and separation monitoring
  8. servo motor PID tuning with feedforward acceleration for robotic joint precision
  9. industrial fieldbus protocols EtherCAT vs PROFINET real-time cycle times
  10. robotic welding seam tracking using laser triangulation sensors

#### Sector 49: Semiconductor Manufacturing & Microelectronics (`SEMI`)
- **Inclusion**: Photolithography wafer steppers, chemical vapor deposition, silicon doping, and integrated circuit cleanroom yields.
- **Exclusion**: Exclude consumer laptop sales or software compiler design (route to TECH, COMP).
- **Queries**:
  1. extreme ultraviolet EUV lithography 13.5nm wavelength pellicle transmission yield
  2. chemical mechanical planarization CMP slurry abrasive selectivity and dishing
  3. silicon wafer thermal oxidation Deal-Grove model oxide thickness calculation
  4. plasma dry etching reactive ion etching RIE aspect ratio dependent etching
  5. atomic layer deposition ALD precursor pulsing and monolayer conformality
  6. FinFET vs gate-all-around GAA nanosheet transistor architecture scaling
  7. silicon ion implantation doping dose and range simulation Pearson IV distribution
  8. semiconductor cleanroom particle counter ISO 14644 Class 1 air filtration
  9. advanced 3D packaging through-silicon via TSV and copper-copper hybrid bonding
  10. wafer defect inspection dark-field laser scattering and e-beam defect review

#### Sector 50: Chemical & Process Engineering (`CHEME`)
- **Inclusion**: Industrial chemical distillation columns, continuous stirred-tank reactors, heat transfer exchangers, and mass balance scaling.
- **Exclusion**: Exclude laboratory bench organic synthesis or petroleum well drilling (route to ORGC, PETR).
- **Queries**:
  1. continuous fractional distillation column McCabe-Thiele theoretical stage calculation
  2. continuous stirred-tank reactor CSTR vs plug flow reactor PFR conversion efficiency
  3. shell and tube heat exchanger log mean temperature difference LMTD sizing
  4. industrial catalytic cracking fluidized bed reactor hydrodynamics and catalyst regeneration
  5. mass and energy balance around chemical ammonia Haber-Bosch synthesis loop
  6. centrifugal pump net positive suction head NPSH available vs required calculation
  7. pressure relief valve PRV sizing for chemical reactor runaway exothermic reaction
  8. liquid-liquid extraction column mass transfer coefficient and solvent extraction
  9. process flow diagram PFD vs piping and instrumentation diagram PID symbols
  10. absorption column gas scrubbing packed tower flooding point and pressure drop

#### Sector 51: Materials Science & Metallurgy (`MATS`)
- **Inclusion**: Metal alloy phase transformations, crystal lattice defects, polymer composite strength, and material corrosion prevention.
- **Exclusion**: Exclude molecular nano-carbon allotropes or heavy excavator mining operations (route to NANO, MINE).
- **Queries**:
  1. iron-carbon phase diagram austenite ferrite pearlite phase transformation kinetics
  2. tensile testing stress-strain curve yield strength strain hardening exponent
  3. carbon fiber reinforced polymer CFRP layup fiber orientation tensile strength
  4. corrosion mechanisms galvanic coupling and cathodic protection sacrificial anodes
  5. grain boundary sliding and Hall-Petch grain refinement strengthening mechanism
  6. precipitation hardening 7075 aluminum alloy solution heat treatment and aging
  7. scanning electron microscopy SEM fracture surface cleavage vs dimpled rupture
  8. creep rupture life estimation using Larson-Miller parameter high temperature alloys
  9. shape memory alloys nickel-titanium Nitinol martensitic phase transformation
  10. Brinell vs Rockwell vs Vickers hardness testing calibration and indent geometry

#### Sector 52: Marine & Naval Engineering (`MARN`)
- **Inclusion**: Vessel naval architecture, ship hull hydrodynamics, marine propeller shafts, and ballast water management.
- **Exclusion**: Exclude legal admiralty maritime claims or commercial cargo dispatching (route to ADMR, FRGT).
- **Queries**:
  1. ship hull hydrostatic curves of form metacentric height GM stability calculation
  2. marine diesel two-stroke engine heavy fuel oil bunkering and turbocharger tuning
  3. propeller open water efficiency Wageningen B-series chart cavitation inception
  4. ship total resistance calculation ITTC-1978 method frictional and wave making drag
  5. ballast water treatment systems electrochlorination vs UV filtration maritime rules
  6. naval ship damage stability flooded compartment permeability SOLAS regulations
  7. marine propeller shaft torsional vibration Holzer tabulation method
  8. dynamic positioning DP-2 thruster allocation algorithm for offshore supply vessels
  9. ship bow bulbous bow design wave cancellation efficiency at service speed
  10. cathodic protection impressed current ICCP design for marine steel vessel hulls

#### Sector 53: Additive Manufacturing & 3D Printing (`ADDM`)
- **Inclusion**: Selective laser sintering (SLS), fused filament fabrication, stereolithography resins, and 3D print slicing parameters.
- **Exclusion**: Exclude high-volume injection molding tooling or standard CNC metal milling (route to INDD, MECH).
- **Queries**:
  1. selective laser melting SLM laser power scan speed volumetric energy density
  2. fused deposition modeling FDM layer adhesion temperature and nozzle flow dynamics
  3. stereolithography SLA UV photopolymer resin cure depth and critical exposure
  4. metal 3D printing residual stress mitigation build plate preheating support structures
  5. slicing software toolpath generation infill patterns gyroid vs rectilinear strength
  6. powder bed fusion binder jetting green part sintering shrinkage compensation
  7. post-processing hot isostatic pressing HIP porosity elimination in additive parts
  8. selective laser sintering SLS nylon 12 virgin vs recycled powder mixing ratio
  9. design for additive manufacturing DfAM topology optimization weight reduction
  10. additive manufacturing in-situ melt pool thermal camera monitoring and defects

#### Sector 54: Nanotechnology & Nanomaterials (`NANO`)
- **Inclusion**: Carbon nanotubes, graphene sheets, colloidal quantum dots, and nanoscale self-assembly surface properties.
- **Exclusion**: Exclude macro-scale structural steel alloys or bulk chemical reactors (route to MATS, CHEME).
- **Queries**:
  1. single-walled carbon nanotubes SWCNT chemical vapor deposition synthesis chirality
  2. graphene chemical exfoliation liquid-phase vs CVD growth sheet resistance
  3. colloidal semiconductor quantum dots quantum confinement effect emission spectra
  4. atomic force microscopy AFM tapping mode surface topography nanometer resolution
  5. gold nanoparticle localized surface plasmon resonance LSPR biosensing assays
  6. molecular self-assembly alkane thiol self-assembled monolayers SAMs on gold
  7. nanofluidic transport through sub-nanometer carbon nanopores ionic selectivity
  8. transmission electron microscopy TEM lattice fringe imaging of nanocrystals
  9. mesoporous silica nanoparticles drug delivery pore volume and surface functionalization
  10. nanolithography block copolymer directed self-assembly sub-10nm pitch patterning

#### Sector 55: HVAC & Thermal Environmental Systems (`HVAC`)
- **Inclusion**: Building thermal comfort engineering, vapor-compression refrigeration, ductwork air distribution, chilled water systems, and building HVAC controls.
- **Exclusion**: Exclude deep subsurface geothermal power generation, high-enthalpy steam turbines, and volcanic heat extraction (route to GEOP).
- **Queries**:
  1. vapor-compression refrigeration cycle thermodynamic coefficient of performance COP
  2. psychrometric chart sensible heat ratio SHR and cooling coil dehumidification
  3. variable air volume VAV system air handling unit static pressure control
  4. cooling tower water evaporation rate approach temperature and drift loss
  5. hydronic closed-loop chilled water distribution primary-secondary pumping design
  6. ductwork air friction loss equal friction method static regain calculation
  7. building thermal envelope R-value and cooling load calculation ASHRAE 90.1
  8. refrigerant selection R32 vs R454B low global warming potential GWP standards
  9. cleanroom HVAC airflow velocity HEPA filter laminar flow air changes per hour
  10. commercial ground-source water-to-air heat pump loop sizing and COP efficiency

#### Sector 56: Fluid Dynamics & Hydraulic Engineering (`FLUD`)
- **Inclusion**: Navier-Stokes computational fluid dynamics (CFD), pipe friction head loss, hydraulic valve actuation, and fluid cavitation.
- **Exclusion**: Exclude municipal drinking water delivery governance (route to WATR).
- **Queries**:
  1. Navier-Stokes equation Reynolds-averaged Navier-Stokes RANS k-epsilon turbulence
  2. pipe flow friction Darcy-Weisbach equation Moody diagram relative roughness
  3. water hammer transient pressure surge wave speed Joukowsky equation
  4. hydraulic pump cavitation net positive suction head margin NPSH margin ratio
  5. boundary layer displacement thickness and momentum thickness on flat plate
  6. computational fluid dynamics mesh boundary layer inflation layer y-plus y+
  7. open channel flow Manning equation hydraulic radius and critical depth
  8. converging-diverging supersonic nozzle flow choked flow and normal shock position
  9. hydraulic cylinder directional control valve spools flow forces pressure drop
  10. vortex shedding frequency Strouhal number and cylinder Karman vortex street

#### Sector 57: Optical & Photonic Engineering (`OPTI`)
- **Inclusion**: Optical laser resonators, physical photon wave propagation in fibers, precision optical lens coatings, beam splitters, and photonic wave guides.
- **Exclusion**: Exclude telecommunication packet routing protocols, IP address switching, and network transport layers (route to NETW).
- **Queries**:
  1. laser resonator cavity stability condition g-parameters confocal configuration
  2. single-mode optical fiber chromatic dispersion and attenuation dB per kilometer
  3. thin-film anti-reflective dielectric coating quarter-wave optical thickness
  4. diffraction grating angular dispersion resolving power Littrow configuration
  5. numerical aperture NA calculation in high magnification microscope objective lenses
  6. polarization maintaining optical fiber PM fiber beat length and extinction ratio
  7. optical beam expansion Keplerian vs Galilean telescope configuration laser collimation
  8. interferometric optical testing Mach-Zehnder interferometer phase shift measurement
  9. photonic crystal waveguide bandgap propagation and slow light phenomena
  10. paraxial ray tracing ABCD matrix method Gaussian beam waist spot size calculation

#### Sector 58: Precision Metrology & Quality Engineering (`METR`)
- **Inclusion**: Coordinate measuring machines (CMM), geometric dimensioning and tolerancing (GD&T), laser interferometers, and ISO 9001 calibration.
- **Exclusion**: Exclude routine financial audit ledgers or general software bug testing (route to FORA, SRE).
- **Queries**:
  1. coordinate measuring machine CMM touch-trigger probe stylus radius compensation
  2. geometric dimensioning and tolerancing GD&T true position datum reference frame
  3. gauge repeatability and reproducibility GR&R ANOVA variance analysis MSA
  4. laser tracker 3D coordinate measurement large volume aerospace assembly
  5. surface roughness measurement stylus profilometer Ra vs Rz parameters
  6. optical comparator profile projector magnification calibration edge detection
  7. interferometric gauge block calibration laser wavelength optical flat fringes
  8. statistical process control SPC X-bar and R charts capability indices Cp and Cpk
  9. roundness and cylindricity measurement least squares circle LSC algorithm
  10. machine tool volumetric kinematic error compensation spatial calibration

#### Sector 59: Geotechnical & Tunnel Engineering (`GEOT`)
- **Inclusion**: Soil mechanics shear strength, tunnel boring machine (TBM) operations, retaining walls, and deep foundation pilings.
- **Exclusion**: Exclude above-ground bridge superstructure design or regional mineral mapping (route to CIVL, GEOL).
- **Queries**:
  1. Mohr-Coulomb failure criterion soil shear strength cohesion and internal friction angle
  2. earth pressure at rest active and passive Rankine vs Coulomb theory
  3. tunnel boring machine TBM earth pressure balance EPB face pressure stabilization
  4. deep foundation pile load capacity skin friction and end bearing in clay
  5. soil consolidation Terzaghi one-dimensional consolidation equation settlement
  6. slope stability analysis Bishop simplified method factor of safety circular slip
  7. standard penetration test SPT N-value correction factors for liquefaction analysis
  8. geotextile reinforcement mechanically stabilized earth MSE wall design
  9. ground improvement dynamic compaction vs stone columns bearing capacity increase
  10. rock mass rating RMR system tunneling support shotcrete and rock bolts

#### Sector 60: Transportation & Rail Infrastructure (`TRAN`)
- **Inclusion**: Transportation network operational planning, railway signaling and track geometry, highway traffic flow engineering, and transit interchange systems.
- **Exclusion**: Exclude civil structural bridge load mechanics, reinforced concrete beam tension, and building structural design (route to CIVL).
- **Queries**:
  1. railway track horizontal alignment transition spiral curve cant and cant deficiency
  2. continuous welded rail CWR thermal track buckling prevention neutral temperature
  3. European Train Control System ETCS Level 2 radio block center RBC architecture
  4. flexible asphalt pavement structural design AASHTO equivalent single axle loads ESAL
  5. signalized intersection traffic signal timing Webster method saturation flow rate
  6. railway turnout frog angle speed restrictions and switch point rail profile
  7. highway interchange geometric design cloverleaf vs diverging diamond DDI capacity
  8. track ballast compaction tamping machine track geometry deviation maintenance
  9. bus rapid transit BRT dedicated lane headway optimization and passenger boarding
  10. roundabout capacity analysis gap acceptance HCM highway capacity manual

#### Sector 61: Acoustic Engineering & Noise Abatement (`ACOU`)
- **Inclusion**: Architectural acoustic absorption, noise barrier transmission loss, vibration dampening isolators, and anechoic chamber testing.
- **Exclusion**: Exclude creative musical composition or multitrack studio sound mastering (route to MUSP).
- **Queries**:
  1. room acoustic reverberation time RT60 Sabine formula absorption coefficient
  2. sound transmission class STC partition wall sound insulation loss ASTM E90
  3. industrial muffler acoustic attenuation transmission loss four-pole matrix method
  4. sound level weighting A-weighting vs C-weighting dBA noise exposure dosimeter
  5. anechoic chamber acoustic wedge cutoff frequency and free-field inverse square law
  6. vibration isolator elastomeric mount natural frequency static deflection sizing
  7. active noise cancellation ANC filtered-X LMS adaptive algorithm in headsets
  8. environmental highway noise barrier diffraction Kurze-Anderson calculation
  9. ductwork acoustic silencer baffle insertion loss aerodynamic pressure drop
  10. building structural impact sound insulation field measurement IIC rating

#### Sector 62: Mining Engineering & Mineral Extraction (`MINE`)
- **Inclusion**: Open-pit mine blasting, underground shaft ventilation, ore crushing circuits, and heavy mining excavator extraction.
- **Exclusion**: Exclude academic geological rock classification or environmental soil cleanup (route to MINR, REMD).
- **Queries**:
  1. open-pit mine bench design overall slope angle and strip ratio economics
  2. underground hard rock mining stoping methods sublevel open stoping layout
  3. mine blast fragmentation sizing Kuz-Ram model explosive powder factor calculation
  4. haul truck fleet dispatching queueing theory shovel match factor optimization
  5. mine ventilation shaft fan pressure air quantity airflow distribution Hardy Cross
  6. mineral processing primary jaw crusher closed side setting CSS throughput
  7. tailings storage facility TSF centerline dam raise stability liquefaction safety
  8. froth flotation copper sulfide ore collector xanthate dosages and recovery rate
  9. acid mine drainage AMD prevention limestone neutralization water treatment
  10. in-situ leaching uranium recovery well field injection and lixiviant chemistry

### Energy, Environment & Natural Resources

#### Sector 63: Solar Photovoltaic & Thermal Systems (`SOLR`)
- **Inclusion**: Photovoltaic silicon cell efficiency, solar inverter string sizing, concentrating solar mirrors, and rooftop solar arrays.
- **Exclusion**: Exclude high-voltage transmission lines or wind turbines (route to ELEC, WIND).
- **Queries**:
  1. monocrystalline silicon solar cell passivated emitter rear cell PERC efficiency
  2. solar PV string inverter maximum power point tracking MPPT algorithm perturb observe
  3. bifacial solar module ground albedo reflection gain and tracking array tilt
  4. concentrated solar power CSP parabolic trough thermal synthetic oil heat transfer
  5. photovoltaic module degradation rate potential induced degradation PID mitigation
  6. rooftop solar net metering vs gross metering feed-in tariff financial payback
  7. perovskite silicon tandem solar cell lab efficiency stability under moisture
  8. solar farm DC to AC ratio inverter clipping optimization levelized cost of energy
  9. photovoltaic temperature coefficient of power output open circuit voltage loss
  10. microinverters vs string inverters with DC optimizers shading tolerance benchmark

#### Sector 64: Wind Energy & Turbine Aerodynamics (`WIND`)
- **Inclusion**: Wind turbine rotor blade aerodynamics, offshore monopile nacelles, yaw/pitch drive mechanisms, and wind farm wake modeling.
- **Exclusion**: Exclude utility grid demand billing or solar power arrays (route to SGRD, SOLR).
- **Queries**:
  1. wind turbine blade aerodynamic stall regulation vs pitch-to-feather control
  2. Betz limit theoretical maximum wind power extraction efficiency 59.3 percent
  3. offshore wind turbine monopile foundation wave scour protection rock dumping
  4. doubly-fed induction generator DFIG vs permanent magnet synchronous generator PMSG
  5. wind farm wake effect Jensen model inter-turbine spacing turbulence intensity
  6. wind turbine nacelle direct drive drivetrain bearing reliability and gearbox failures
  7. Weibull probability distribution wind resource assessment capacity factor calculation
  8. floating offshore wind turbine spar-buoy vs semi-submersible platform stability
  9. wind turbine acoustic noise tip speed ratio blade trailing edge serrations
  10. extreme wind gust loads IEC 61400-1 design standards yaw system brake mechanics

#### Sector 65: Battery Technologies & Energy Storage (`BATT`)
- **Inclusion**: Electrochemical energy storage cell designs, lithium-ion/solid-state chemistries, battery management systems (BMS), and physical battery manufacturing.
- **Exclusion**: Exclude utility-wide grid load dispatch software, power transmission lines, and dynamic electricity pricing (route to SGRD, ELEC).
- **Queries**:
  1. lithium-ion battery cathode materials NMC811 vs lithium iron phosphate LFP safety
  2. solid-state battery ceramic sulfide electrolyte interface resistance and dendrites
  3. battery management system BMS passive vs active cell balancing algorithms
  4. state of charge SOC estimation extended Kalman filter open circuit voltage curve
  5. battery thermal runaway separator meltdown exothermic decomposition temperatures
  6. vanadium redox flow battery electrolyte storage capacity and membrane crossover
  7. grid-scale battery energy storage system BESS four-hour duration economics
  8. cycle life degradation mechanisms solid electrolyte interphase SEI layer growth
  9. silicon anode volume expansion mitigation carbon nanotube composite binders
  10. C-rate discharge efficiency Peukert law battery internal resistance impedance

#### Sector 66: Nuclear Power & Reactor Engineering (`NUCL`)
- **Inclusion**: Nuclear reactor core fission, uranium fuel rod assemblies, coolant loop safety systems, and small modular reactors (SMR).
- **Exclusion**: Exclude experimental tokamak plasma fusion research or diagnostic nuclear radiology (route to PLAS, RAD).
- **Queries**:
  1. pressurized water reactor PWR primary coolant loop neutron reactivity coefficient
  2. boiling water reactor BWR void coefficient of reactivity and steam separator efficiency
  3. small modular reactor SMR passive safety systems decay heat removal natural circulation
  4. uranium dioxide UO2 fuel pellet cladding zircaloy oxidation and burnup limits
  5. delayed neutron fraction beta effective reactor control rod worth and period
  6. nuclear fuel reprocessing PUREX solvent extraction plutonium uranium separation
  7. spent nuclear fuel dry cask storage containment radiation shielding canister
  8. high temperature gas-cooled reactor HTGR TRISO fuel particle retention integrity
  9. molten salt reactor MSR liquid fluoride thorium fuel dissolution and freeze plug
  10. probabilistic risk assessment PRA core damage frequency CDF in nuclear plants

#### Sector 67: Hydroelectric Power & Dam Infrastructure (`HYDR`)
- **Inclusion**: Hydroelectric dam penstocks, Francis/Pelton water turbine generators, reservoir spillway design, and pumped hydro storage.
- **Exclusion**: Exclude ocean coral biology or urban wastewater treatment (route to OCEN, WWTR).
- **Queries**:
  1. Francis water turbine runner blade cavitation erosion and tailrace submergence
  2. pumped storage hydropower PSH round-trip thermodynamic efficiency and cycle time
  3. hydroelectric dam penstock hydraulic transient water hammer surge tank design
  4. Pelton wheel impulse turbine nozzle needle valve jet deflection efficiency
  5. spillway ogee crest discharge capacity rating curve and flip bucket aerator
  6. run-of-river hydroelectric environmental fish ladder bypass passage design
  7. Kaplan adjustable blade propeller turbine low head efficiency off-design operation
  8. concrete gravity dam uplift pressure drainage gallery grout curtain inspection
  9. reservoir sedimentation sluicing density currents and dead storage depletion
  10. hydroelectric governor frequency control droop speed response governor deadband

#### Sector 68: Hydrogen Production & Fuel Cells (`HGEN`)
- **Inclusion**: Proton exchange membrane (PEM) water electrolysis, compressed hydrogen storage vessels, and hydrogen fuel cell stacks.
- **Exclusion**: Exclude natural gas cryogenic liquefaction or battery storage (route to NGAS, BATT).
- **Queries**:
  1. proton exchange membrane PEM water electrolyzer catalyst iridium loading vs activity
  2. alkaline water electrolysis KOH electrolyte operating temperature cell overpotential
  3. solid oxide electrolyzer cell SOEC high temperature steam electrolysis efficiency
  4. compressed hydrogen gas 700 bar carbon fiber composite storage tank Type IV
  5. proton exchange membrane fuel cell PEMFC gas diffusion layer water flooding
  6. green hydrogen levelized cost of production electricity source capacity factor
  7. cryogenic liquid hydrogen boil-off rate insulation vacuum jacketed vessels
  8. hydrogen embrittlement of pipeline steels slow strain rate tensile testing
  9. metal hydride chemical hydrogen storage reversible absorption desorption pressure
  10. fuel cell balance of plant air compressor and hydrogen recirculation ejector

#### Sector 69: Geothermal Energy Systems (`GEOP`)
- **Inclusion**: Deep subsurface hydrothermal power plants, binary-cycle geothermal steam turbines, downhole high-temperature brine extraction, and utility district heating.
- **Exclusion**: Exclude building indoor air conditioning, ductwork ventilation, and standard residential climate control (route to HVAC).
- **Queries**:
  1. binary-cycle geothermal power plant organic Rankine cycle ORC working fluids
  2. enhanced geothermal systems EGS hydraulic reservoir stimulation microseismic monitoring
  3. flash steam geothermal power plant cyclone steam separator moisture removal
  4. geothermal well downhole temperature and pressure logging enthalpy calculation
  5. high salinity geothermal brine silica scaling inhibitor chemical dosing
  6. district heating geothermal doublet production injection well spacing thermal breakthrough
  7. geothermal directional drilling high temperature turbodrill elastomer degradation
  8. supercritical geothermal reservoirs deep crustal drilling magma boundary heat
  9. corrosion resistant casing alloys in acidic hydrogen sulfide geothermal wells
  10. geothermal reservoir depletion pressure decline and reinjection tracer tests

#### Sector 70: Petroleum Exploration & Oil Refining (`PETR`)
- **Inclusion**: Crude oil drilling rigs, offshore platforms, fractional petroleum distillation towers, and catalytic cracking into fuels.
- **Exclusion**: Exclude natural gas liquefaction trains or plastic consumer molding (route to NGAS, INDD).
- **Queries**:
  1. 3D reflection seismic survey acoustic impedance reservoir structural trap mapping
  2. directional drilling rotary steerable systems MWD gamma ray mud pulse telemetry
  3. crude oil distillation atmospheric and vacuum column fraction cuts boiling points
  4. fluid catalytic cracking FCC zeolite catalyst regeneration coke burning kinetics
  5. well logging Archie water saturation equation Archie parameters in sandstone
  6. hydraulic fracturing horizontal shale wells proppant transport and net pressure
  7. hydrotreating desulfurization HDS reactor catalyst cobalt-molybdenum on alumina
  8. delayed coking drum cycle decoking hydraulic cutter and petroleum coke yields
  9. reservoir drive mechanisms water drive vs solution gas drive recovery factor
  10. enhanced oil recovery EOR miscible CO2 injection minimum miscibility pressure

#### Sector 71: Natural Gas Processing & LNG Infrastructure (`NGAS`)
- **Inclusion**: Natural gas dehydration, amine sweetening, cryogenic Liquefied Natural Gas (LNG) liquefaction trains, and LNG tankers.
- **Exclusion**: Exclude crude petroleum cracking or hydrogen fuel cells (route to PETR, HGEN).
- **Queries**:
  1. natural gas dehydration triethylene glycol TEG contactor water dew point depression
  2. acid gas removal MDEA amine sweetening hydrogen sulfide and carbon dioxide absorption
  3. liquefied natural gas LNG cryogenic liquefaction C3MR mixed refrigerant cycle
  4. LNG carrier containment membrane systems GTT Mark III boil-off gas reliquefaction
  5. natural gas liquid NGL fractionation deethanizer depropanizer debutanizer columns
  6. mercury removal adsorption beds in natural gas pre-treatment for cryogenic cold boxes
  7. LNG regasification terminal submerged combustion vaporizers vs open rack vaporizers
  8. turboexpander refrigeration for natural gas deep ethane recovery processing
  9. natural gas pipeline compressor station centrifugal compressor surge control
  10. methane slip reduction in natural gas gathering pipelines and flare emissions

#### Sector 72: Smart Grid & Power Distribution Management (`SGRD`)
- **Inclusion**: Digital utility telemetry, advanced metering infrastructure (AMI), automated demand-response software, dynamic time-of-use pricing, and microgrid digital orchestration.
- **Exclusion**: Exclude physical high-voltage transmission towers, heavy substation transformers, and battery cell electrochemistry (route to ELEC, BATT).
- **Queries**:
  1. advanced metering infrastructure AMI smart meter cellular mesh network architecture
  2. distribution management system DMS fault location isolation and service restoration FLISR
  3. dynamic line rating DLR ampacity monitoring overhead transmission conductor sag
  4. automated demand response OpenADR protocol industrial peak shaving incentives
  5. time-of-use TOU electricity rate schedule consumer elasticity load shifting
  6. microgrid islanding detection passive vs active frequency drift algorithms
  7. distributed energy resource management system DERMS rooftop solar voltage regulation
  8. volt-VAR optimization VVO substation load tap changers and capacitor bank switching
  9. phasor measurement units PMU synchrophasor data collection wide area monitoring
  10. cybersecurity intrusion detection for DNP3 and IEC 61850 substation protocols

#### Sector 73: Carbon Capture, Utilization & Storage (`CCUS`)
- **Inclusion**: Post-combustion chemical amine CO2 scrubbers, Direct Air Capture (DAC) contactors, and deep geological saline CO2 injection.
- **Exclusion**: Exclude forestry canopy preservation or macro climate trend modeling (route to FORE, CLIM).
- **Queries**:
  1. post-combustion carbon capture monoethanolamine MEA reboiler energy consumption
  2. direct air capture DAC solid sorbent adsorption regeneration temperature vacuum desorption
  3. supercritical CO2 pipeline transportation phase envelope dense phase flow dynamics
  4. geological CO2 sequestration deep saline aquifer capillary trapping and caprock integrity
  5. mineral carbonation serpentinite olivine CO2 mineralization exothermal reaction
  6. calcium looping CO2 capture carbonator calciner fluidized bed cycling kinetics
  7. CO2 enhanced oil recovery CO2-EOR storage quantification mass balance accounting
  8. membrane gas separation polymeric hollow fiber CO2 nitrogen selectivity permeability
  9. monitoring measurement and verification MMV surface seismic 4D monitoring of CO2 plume
  10. industrial CO2 utilization electrochemical reduction of CO2 into ethylene syngas

#### Sector 74: Climate Science & Meteorological Modeling (`CLIM`)
- **Inclusion**: Atmospheric general circulation models (GCM), greenhouse gas radiative forcing, hurricane tracking, and global temperature trends.
- **Exclusion**: Exclude local industrial smokestack air scrubbers (route to AIRQ).
- **Queries**:
  1. coupled model intercomparison project CMIP6 equilibrium climate sensitivity ECS
  2. atmospheric radiative transfer greenhouse gas longwave absorption bands HITRAN
  3. El Niño Southern Oscillation ENSO oceanic Niño index sea surface temperature anomaly
  4. numerical weather prediction WRF model parameterization boundary layer physics
  5. Doppler weather radar dual-polarization hydrometeor classification differential reflectivity
  6. Atlantic Meridional Overturning Circulation AMOC proxy stability freshwater hosing
  7. stratospheric ozone hole Antarctic polar vortex heterogeneous chlorofluorocarbon chemistry
  8. ice core paleoclimate proxies delta-18O oxygen isotope ratio temperature reconstruction
  9. aerosol direct and indirect radiative forcing cloud condensation nuclei albedo
  10. baroclinic instability mid-latitude cyclone genesis potential vorticity conservation

#### Sector 75: Water Resource Management & Hydrology (`WATR`)
- **Inclusion**: Watershed river basin runoff, underground aquifer replenishment rates, flood control levees, and municipal potable water storage.
- **Exclusion**: Exclude sewage wastewater treatment plants or marine ocean currents (route to WWTR, OCEN).
- **Queries**:
  1. rainfall-runoff hydrologic modeling HEC-HMS unit hydrograph calibration
  2. groundwater flow MODFLOW finite-difference simulation unconfined aquifer drawdown
  3. watershed flood routing Muskingum-Cunge method channel reach attenuation
  4. reservoir rule curves flood control storage vs conservation pool reallocation
  5. Theis equation pumping test well drawdown transmissivity and storativity calculation
  6. drought monitoring indices standardized precipitation index SPI vs Palmer drought PDSI
  7. evapotranspiration calculation Penman-Monteith equation reference crop FAO-56
  8. river sediment transport bed load Einstein equation vs Meyer-Peter Muller formula
  9. transboundary river basin water allocation treaty international water law principles
  10. urban stormwater retention basin detention volume rational method peak discharge

#### Sector 76: Wastewater Treatment & Desalination (`WWTR`)
- **Inclusion**: Municipal activated sludge biological aeration, industrial effluent clarification, seawater reverse osmosis desalination, and brine outfall.
- **Exclusion**: Exclude solid municipal trash sorting or clean mountain river basin hydrology (route to WAST, WATR).
- **Queries**:
  1. activated sludge secondary wastewater treatment biological nutrient removal BNR process
  2. seawater reverse osmosis SWRO energy recovery devices isobaric pressure exchangers
  3. membrane bioreactor MBR submerged hollow fiber fouling critical flux monitoring
  4. anaerobic sludge digestion biogas production volatile solids reduction methane yield
  5. wastewater disinfection ultraviolet UV dose vs free chlorine contact time CT values
  6. coagulation flocculation jar testing optimum alum coagulant dose and pH
  7. desalination concentrate brine disposal marine outfall diffuser dilution modeling
  8. moving bed biofilm reactor MBBR carrier media filling fraction nitrification rate
  9. advanced oxidation processes AOP UV hydrogen peroxide for pharmaceutical micropollutants
  10. dissolved air flotation DAF saturator pressure microbubble size for grease removal

#### Sector 77: Solid Waste Management & Recycling (`WAST`)
- **Inclusion**: Materials recovery facilities (MRF), municipal waste sorting, post-consumer plastic reprocessing, and sanitary landfill liners.
- **Exclusion**: Exclude hazardous chemical soil contamination remediation or sewage aeration (route to REMD, WWTR).
- **Queries**:
  1. materials recovery facility MRF optical near-infrared NIR sorter polymer identification
  2. sanitary landfill double composite liner system HDPE geomembrane and clay permeability
  3. landfill leachate treatment reverse osmosis vs sequence batch reactor SBR
  4. municipal solid waste incineration mass-burn grate boiler energy recovery steam turbine
  5. mechanical biological treatment MBT refuse-derived fuel RDF calorific value
  6. post-consumer PET plastic bottle flake washing and chemical depolymerization recycling
  7. landfill methane gas capture wellhead vacuum header pipe extraction LFG to energy
  8. composting windrow temperature pathogen kill thermophilic phase and C to N ratio
  9. electronic waste e-waste PCB printed circuit board mechanical shredding and eddy current
  10. extended producer responsibility EPR solid waste management legislative schemes

#### Sector 78: Environmental Remediation & Pollution Cleanup (`REMD`)
- **Inclusion**: Brownfield heavy metal soil excavation, groundwater pump-and-treat systems, bioremediation microbes, and toxic site decontamination.
- **Exclusion**: Exclude routine municipal curbside trash collection (route to WAST).
- **Queries**:
  1. soil vapor extraction SVE vacuum blower air permeability radius of influence
  2. groundwater in-situ chemical oxidation ISCO sodium persulfate vs Fenton reagent
  3. phytoremediation heavy metal hyperaccumulating plants soil stabilization
  4. chlorinated solvents DNAPL source zone biodegradation enhanced reductive dechlorination
  5. permeable reactive barrier PRB zero-valent iron ZVI groundwater plume treatment
  6. brownfield site redevelopment environmental phase II site assessment ASTM E1903
  7. bioventing hydrocarbon contaminated soil oxygen respiration testing degradation rate
  8. thermal desorption ex-situ rotary kiln organic contaminant thermal stripping
  9. PFAS remediation per- and polyfluoroalkyl substances granular activated carbon vs ion exchange
  10. heavy metal soil stabilization cementitious pozzolanic binder leaching toxicity TCLP

#### Sector 79: Forestry & Silviculture Management (`FORE`)
- **Inclusion**: Commercial timber harvest rotation, forest tree canopy inventory, wildfire fuel thinning, and re-forestation sapling nurseries.
- **Exclusion**: Exclude agricultural food crop harvesting or integrated farm silvopasture (route to AGRN, AGRF).
- **Queries**:
  1. even-aged clearcutting vs uneven-aged selection silviculture timber yield growth
  2. forest tree inventory LiDAR point cloud canopy height tree diameter at breast height DBH
  3. prescribed burn fire behavior fuel loading Rothermel surface fire spread model
  4. commercial pine plantation thinning schedules basal area stand density index SDI
  5. tree nursery containerized seedling propagation mycorrhizal root inoculation
  6. bark beetle infestation Dendroctonus pheromone trapping and tree salvage logging
  7. sustainable forest management certification FSC vs SFI auditing compliance
  8. cable yarding timber harvesting steep slope terrain anchor rigging mechanics
  9. silvicultural herbicide application competing brush control glyphosate vs triclopyr
  10. forest carbon offset project baseline additionality tree biomass allometric equations

#### Sector 80: Oceanography & Marine Ecosystems (`OCEN`)
- **Inclusion**: Global ocean thermohaline circulation currents, marine trophic plankton webs, coral reef bleaching, and deep-sea benthic surveying.
- **Exclusion**: Exclude commercial naval ship design or offshore fish farm feeding (route to MARN, AQUA).
- **Queries**:
  1. thermohaline ocean circulation North Atlantic deep water formation buoyancy flux
  2. coral reef scleractinian symbiont thermal stress degree heating weeks bleaching index
  3. marine pelagic trophic food web phytoplankton primary production carbon export
  4. ocean acoustic tomography underwater SOFAR channel sound speed profile monitoring
  5. estuarine salinity intrusion tidal prism model and freshwater discharge mixing
  6. deep-sea hydrothermal vent benthic ecology chemosynthesis sulfur oxidizing bacteria
  7. marine protected areas MPA reserve design spillover effect biomass recovery
  8. ocean acidification Aragonite saturation state calcifying organism shell dissolution
  9. satellite ocean color chlorophyll-a concentration retrieval OC4 empirical algorithm
  10. coastal upwelling wind-driven Ekman transport coastal sea surface temperature drop

#### Sector 81: Air Quality Engineering & Emission Abatement (`AIRQ`)
- **Inclusion**: Industrial flue gas baghouses, electrostatic precipitators, catalytic NOx converters, and urban particulate matter (PM2.5) monitoring.
- **Exclusion**: Exclude planetary-scale global climate modeling (route to CLIM).
- **Queries**:
  1. industrial baghouse pulse-jet fabric filter air-to-cloth ratio pressure drop cleaning
  2. electrostatic precipitator ESP corona discharge particle migration velocity Deutsch formula
  3. selective catalytic reduction SCR NOx ammonia injection grid catalyst deactivation
  4. continuous emissions monitoring system CEMS flue gas analyzer certification EPA Method 7E
  5. ambient fine particulate matter PM2.5 federal reference method gravimetric sampling
  6. Gaussian plume atmospheric dispersion modeling AERMOD ground-level concentration
  7. wet flue gas desulfurization FGD limestone slurry scrubbing sulfur dioxide removal
  8. regenerative thermal oxidizer RTO VOC volatile organic compound destruction efficiency
  9. fugitive dust emissions industrial haul roads suppressant chemical application rate
  10. catalytic oxidizer platinum palladium monolith for industrial solvent abatement

#### Sector 82: Bioenergy & Biofuel Production (`BIOE`)
- **Inclusion**: Industrial energy biomass conversion, cellulosic fuel ethanol, vegetable oil transesterification into biodiesel, biogas digestion, and algae fuel lipids.
- **Exclusion**: Exclude potable alcoholic beverages, barley beer brewing, and commercial spirits distillation (route to BREW).
- **Queries**:
  1. first generation vs second generation cellulosic ethanol enzymatic hydrolysis yields
  2. biodiesel transesterification vegetable oil methanol base catalyst sodium hydroxide
  3. biomass fast pyrolysis fluidized bed bio-oil liquid yield and oxygen content
  4. anaerobic digester biogas scrubbing biomethane upgrading water wash vs membrane
  5. microalgae open raceway pond lipid productivity harvesting dissolved air flotation
  6. biomass gasification synthesis gas syngas composition tar cracking nickel catalysts
  7. hydrotreated vegetable oil HVO renewable diesel catalytic hydrodeoxygenation
  8. corn dry mill ethanol fermentation Saccharomyces yeast alcohol tolerance and distillation
  9. biomass pelletizing wood pelletization die pressure moisture binder requirements
  10. life cycle greenhouse gas emissions intensity of aviation sustainable fuel SAF

### Finance, Banking & Economics

#### Sector 83: Commercial & Retail Banking (`BANK`)
- **Inclusion**: Consumer checking and savings accounts, commercial business loans, residential mortgage underwriting, and retail branch banking.
- **Exclusion**: Exclude investment bank IPO underwriting or central bank policy rates (route to IBNK, CENT).
- **Queries**:
  1. commercial real estate loan underwriting debt service coverage ratio DSCR calculation
  2. retail banking customer deposit beta sensitivity during central bank rate hike cycle
  3. loan loss provisioning CECL current expected credit loss methodology implementation
  4. evaluating residential mortgage loan-to-value LTV limits and private mortgage insurance
  5. bank branch retail teller operations cash vault management and float optimization
  6. commercial revolving line of credit borrowing base inventory accounts receivable formula
  7. overdraft protection regulations and consumer deposit account fee disclosures
  8. bank asset liability committee ALCO interest rate risk in banking book IRRBB
  9. small business administration SBA 7a loan guarantee qualification guidelines
  10. automated teller machine ATM cash replenishment routing heuristics and security

#### Sector 84: Investment Banking & Capital Markets (`IBNK`)
- **Inclusion**: Initial Public Offerings (IPO), corporate mergers & acquisitions (M&A) advisory, syndicated debt underwriting, and institutional bond issuance.
- **Exclusion**: Exclude consumer retail deposit accounts or automated algorithmic trading desks (route to BANK, QFIN).
- **Queries**:
  1. discounted cash flow DCF enterprise valuation terminal value exit multiple vs perpetuity
  2. syndicated leveraged loan bookbuilding primary syndication flex pricing terms
  3. initial public offering IPO S-1 filing SEC registration and institutional roadshow
  4. mergers and acquisitions M&A fairness opinion valuation methodologies comparable company analysis
  5. high-yield corporate bond issuance indenture restrictive covenants and incurrence test
  6. convertible bond arbitrage delta hedging gamma scalping valuation Black-Scholes
  7. special purpose acquisition company SPAC trust account redemption and de-SPAC merger
  8. equity research earnings model quarterly consensus estimate revision sensitivity
  9. underwriting syndicate greenshoe over-allotment option stabilization mechanism
  10. corporate divestiture carve-out financial statements transition service agreements TSA

#### Sector 85: Quantitative Finance & Algorithmic Trading (`QFIN`)
- **Inclusion**: Black-Scholes derivatives pricing models, high-frequency algorithmic trade execution, statistical arbitrage, and stochastic financial modeling.
- **Exclusion**: Exclude passive long-term mutual fund asset allocation or venture capital investing (route to ASST, VCPE).
- **Queries**:
  1. Black-Scholes option pricing partial differential equation analytical solution and Greeks
  2. high-frequency limit order book market making bid-ask spread inventory risk Avellaneda-Stoikov
  3. statistical arbitrage pairs trading cointegration Johansen test mean reversion half-life
  4. stochastic volatility models Heston model characteristic function calibration to smiles
  5. execution algorithms VWAP vs TWAP vs Implementation Shortfall slippage minimization
  6. order book microstructural features order flow toxicity VPIN calculation
  7. Monte Carlo simulation path-dependent barrier option pricing antithetic variates
  8. machine learning feature engineering for cross-sectional stock return prediction
  9. ultra-low latency FPGA network interface card packet timestamping in trading
  10. risk parity portfolio optimization equal risk contribution sequential quadratic programming

#### Sector 86: Asset Management & Institutional Funds (`ASST`)
- **Inclusion**: Long-term portfolio asset allocation, index fund ETF creation/rebalancing, sovereign wealth funds, and pension fund asset-liability management.
- **Exclusion**: Exclude early-stage startup equity investing or microsecond trade execution (route to VCPE, QFIN).
- **Queries**:
  1. strategic asset allocation modern portfolio theory Markowitz mean-variance efficient frontier
  2. exchange traded fund ETF authorized participant creation redemption in-kind mechanism
  3. factor investing smart beta value momentum quality size exposure tilt regression
  4. pension fund liability-driven investing LDI cash flow matching and duration immunization
  5. active fund manager performance attribution Brinson-Hood-Beebower allocation selection effect
  6. endowment spending policy formula rolling average inflation smoothed payouts
  7. mutual fund tracking error calculation active share benchmark divergence
  8. institutional investment policy statement IPS risk tolerance and liquidity constraints
  9. fixed income duration and convexity immunizing against non-parallel yield curve shifts
  10. evaluating alternative asset allocations private debt real estate infrastructure return correlation

#### Sector 87: Venture Capital & Private Equity (`VCPE`)
- **Inclusion**: Startup seed financing rounds, preferred equity term sheets, leveraged buyout (LBO) transactions, and corporate turnaround restructuring.
- **Exclusion**: Exclude publicly traded index ETF investments or commercial bank loans (route to ASST, BANK).
- **Queries**:
  1. venture capital term sheet liquidation preference 1x non-participating vs participating
  2. private equity leveraged buyout LBO financial model debt paydown and IRR returns
  3. startup capitalization table cap table waterfall model SAFEs convertible notes dilution
  4. PE portfolio company add-on bolt-on acquisition platform multiple arbitrage strategy
  5. venture debt lending warrants loan covenants runway extension for Series B startups
  6. private equity fund carried interest 2-and-20 structure 8 percent hurdle rate waterfall
  7. startup due diligence unit economics customer acquisition cost CAC to lifetime value LTV
  8. management buyout MBO equity rollover sponsor co-investment agreements
  9. PE secondary buyout GP-led secondary fund continuation vehicle valuation
  10. growth equity minority investment anti-dilution weighted average adjustment formulas

#### Sector 88: Fintech & Digital Payment Infrastructure (`FNTK`)
- **Inclusion**: Credit card processing networks, online payment gateway APIs, real-time consumer peer-to-peer transfers, and mobile wallet tokenization.
- **Exclusion**: Exclude decentralized blockchain liquidity pools or traditional branch teller desks (route to DEFI, BANK).
- **Queries**:
  1. payment card network interchange fees merchant discount rate MDR breakdown interchange-plus
  2. payment gateway ISO 8583 financial transaction messaging format card authorization
  3. open banking API account information service provider AISP payment initiation PISP
  4. credit card payment tokenization EMVCo network tokens vs gateway tokens PCI-DSS
  5. real-time payment rails FedNow vs The Clearing House RTP ISO 20022 messaging
  6. merchant acquiring chargeback dispute representment evidence arbitration process
  7. buy now pay later BNPL consumer merchant fee model credit loss underwriting
  8. cross-border payment remittance corridor FX spread and correspondent banking hops
  9. digital wallet Apple Pay Google Pay secure element host card emulation HCE
  10. embedded finance banking-as-a-service BaaS compliance sponsor bank charter model

#### Sector 89: Insurance & Actuarial Science (`INSR`)
- **Inclusion**: Actuarial mortality tables, property casualty claim loss reserves, catastrophe underwriting, and reinsurance policy treaties.
- **Exclusion**: Exclude enterprise treasury cash management or financial crime investigations (route to TRES, FORA).
- **Queries**:
  1. life table actuarial mortality rate force of mortality Gompertz-Makeham law
  2. property casualty loss reserving chain ladder Bornhuetter-Ferguson actuarial method
  3. catastrophe risk modeling hurricane storm surge exceedance probability curve
  4. commercial general liability underwriting loss ratio expense ratio combined ratio
  5. reinsurance treaty structures quota share vs excess of loss stop-loss attachment
  6. actuarial life insurance premium net level reserve prospective reserve calculation
  7. workers compensation insurance experience modification factor E-Mod calculation
  8. solvency II regulatory capital requirement SCR internal model standard formula
  9. auto insurance telematics usage-based insurance UBI driving score actuarial pricing
  10. directors and officers D&O insurance policy side A B C coverage exclusions

#### Sector 90: Financial Risk & Capital Compliance (`FRSK`)
- **Inclusion**: Value-at-Risk (VaR) calculations, counterparty credit exposure stress testing, Basel capital adequacy ratios, and market risk hedging.
- **Exclusion**: Exclude routine corporate tax filing or operational employee payroll (route to TAX, HRTA).
- **Queries**:
  1. Value at Risk VaR historical simulation vs parametric vs Monte Carlo 99 percent 10-day
  2. expected shortfall conditional VaR coherent risk measure subadditivity property
  3. Basel III capital adequacy framework CET1 Tier 1 risk-weighted assets RWA
  4. counterparty credit risk potential future exposure PFE and credit valuation adjustment CVA
  5. liquidity coverage ratio LCR high quality liquid assets HQLA 30-day stress outflow
  6. Comprehensive Capital Analysis and Review CCAR Federal Reserve macroeconomic stress test
  7. interest rate risk in the banking book IRRBB economic value of equity EVE sensitivity
  8. margin requirement for non-centrally cleared OTC derivatives BCBS-IOSCO framework
  9. model risk management SR 11-7 conceptual soundness model validation benchmarks
  10. operational risk capital modeling loss distribution approach LDA extreme value theory

#### Sector 91: Corporate Treasury & Working Capital (`TRES`)
- **Inclusion**: Enterprise cash liquidity forecasting, intercompany cash sweeps, foreign exchange (FX) currency exposure hedging, and commercial paper issuance.
- **Exclusion**: Exclude external venture capital equity raising or retail bank mortgages (route to VCPE, BANK).
- **Queries**:
  1. cash conversion cycle CCC inventory days receivable days payable days optimization
  2. corporate cash flow forecasting 13-week direct cash flow projection model
  3. intercompany cross-border physical pooling vs zero-balance accounts ZBA cash sweeps
  4. foreign exchange FX transaction vs translation exposure balance sheet hedging with forwards
  5. corporate commercial paper issuance Tier 1 vs Tier 2 dealer-placed backup liquidity
  6. interest rate swap hedging fixed-to-floating rate corporate bond portfolio
  7. bank relationship scorecards corporate treasury fee tracking and wallet allocation
  8. treasury management system TMS SWIFT MT940 statement automated reconciliation
  9. supply chain finance reverse factoring working capital balance sheet reclassification
  10. corporate investment policy short-term liquidity government money market fund allocation

#### Sector 92: Decentralized Finance & Digital Assets (`DEFI`)
- **Inclusion**: Automated market maker (AMM) token liquidity pools, decentralized collateralized lending protocols, algorithmic stablecoins, and on-chain staking.
- **Exclusion**: Exclude underlying base blockchain peer-to-peer node networking or traditional fiat payment gateways (route to BCN, FNTK).
- **Queries**:
  1. constant product market maker automated market maker AMM Uniswap v2 invariant x*y=k
  2. concentrated liquidity AMM Uniswap v3 fee tiers price range tick mathematical model
  3. over-collateralized crypto lending protocol liquidation loan-to-value collateral factor
  4. algorithmic stablecoin mint-and-burn mechanics death spiral arbitrage vulnerabilities
  5. decentralized exchange order book Central Limit Order Book CLOB on L2 rollups
  6. impermanent loss calculation formula providing liquidity in crypto automated market makers
  7. flash loan arbitrage transactions atomic execution smart contract simulation
  8. staking yield proof-of-stake validator rewards slashing risk liquid staking derivatives
  9. governance token voting delegation timelock quadratic voting mechanism
  10. smart contract oracle manipulation attacks time-weighted average price TWAP protection

#### Sector 93: Central Banking & Monetary Policy (`CENT`)
- **Inclusion**: Federal interbank target interest rates, central bank open-market quantitative easing, reserve requirements, and inflation rate management.
- **Exclusion**: Exclude retail consumer checking accounts or commercial bank car loans (route to BANK).
- **Queries**:
  1. Taylor rule monetary policy interest rate reaction function inflation and output gap
  2. central bank open market operations overnight reverse repurchase agreement repo facility
  3. quantitative easing QE transmission channels portfolio rebalancing and signaling effect
  4. central bank balance sheet expansion federal funds effective rate corridor system
  5. forward guidance time inconsistency problem commitment vs discretion central banks
  6. interbank unsecured lending rate SOFR vs legacy LIBOR transition methodology
  7. central bank digital currency CBDC two-tier retail vs wholesale model monetary impact
  8. foreign exchange reserves intervention currency sterilization open market sales
  9. lender of last resort Bagehot dictum discount window collateral haircut policy
  10. central bank independence political economy institutional credibility inflation targeting

#### Sector 94: Macroeconomics & International Trade Policy (`MACR`)
- **Inclusion**: Gross domestic product (GDP) growth aggregation, international balance of payments, import/export tariff impacts, and currency trade parity.
- **Exclusion**: Exclude firm-level corporate management decisions or corporate tax filings (route to ORGB, TAX).
- **Queries**:
  1. gross domestic product GDP expenditure approach consumption investment government net exports
  2. Mundell-Fleming model open economy IS-LM under floating vs fixed exchange rate
  3. Phillips curve inflation unemployment tradeoff short-run vs long-run expectations-augmented
  4. current account deficit balance of payments national savings investment identity
  5. Ricardian comparative advantage trade theory opportunity cost terms of trade
  6. tariff incidence deadweight loss domestic producer surplus vs consumer surplus loss
  7. purchasing power parity PPP absolute vs relative Big Mac index exchange valuation
  8. dynamic stochastic general equilibrium DSGE macroeconomic models calibration
  9. real effective exchange rate REER trade-weighted export competitiveness calculation
  10. gravity model of international trade distance bilateral GDP border barrier effects

#### Sector 95: Real Estate Finance & REITs (`REIT`)
- **Inclusion**: Real Estate Investment Trust (REIT) structures, commercial mortgage-backed securities (CMBS), real estate capitalization rates, and property lease yields.
- **Exclusion**: Exclude physical building HVAC maintenance or civil bridge construction (route to FACM, CIVL).
- **Queries**:
  1. real estate net operating income NOI and capitalization rate cap rate property valuation
  2. funds from operations FFO vs adjusted funds from operations AFFO REIT cash flow
  3. commercial mortgage-backed securities CMBS conduit loan tranche credit ratings
  4. real estate investment trust REIT 90 percent taxable income distribution dividend test
  5. triple net lease NNN commercial property tenant operating expense reimbursement
  6. real estate discounted cash flow DCF reversionary cap rate terminal value sale
  7. debt yield ratio in commercial real estate lending underwriting safety buffer
  8. REIT net asset value NAV per share calculation private market property appraisal
  9. mezzanine real estate debt intercreditor agreement foreclosure remedies senior lender
  10. real estate 1031 like-kind tax-deferred exchange qualified intermediary timeline

#### Sector 96: Commodity Markets & Trade Finance (`COMM`)
- **Inclusion**: Agricultural and metal commodity futures contracts, contango/backwardation curves, letters of credit, and physical trade bills of lading.
- **Exclusion**: Exclude physical cargo ocean shipping operations or consumer retail credit cards (route to FRGT, CRED).
- **Queries**:
  1. commodity futures term structure contango vs normal backwardation roll yield
  2. letter of credit commercial documentary LC UCP 600 rules discrepant documents
  3. commodity warehouse receipts electronic warrant collateralized trade financing
  4. freight forward agreements FFA hedging dry bulk Capesize vessel shipping rates
  5. London Metal Exchange LME physical settlement warrant cancellation stocks
  6. basis risk in agricultural grain futures hedging cash price local elevator
  7. crude oil crack spread 3-2-1 refinery gross margin futures hedging strategy
  8. trade finance structured commodity finance borrowing base facility collateral monitoring
  9. export credit agency ECA financing OECD consensus rules buyer credit facility
  10. pre-export finance PXF facility commodity export performance risk mitigation

#### Sector 97: Wealth Management & Private Banking (`WLTH`)
- **Inclusion**: High-net-worth individual estate planning, multi-generational family office trusts, personalized tax-advantaged gifting, and private client portfolios.
- **Exclusion**: Exclude mass consumer retail branch banking or corporate IPO underwriting (route to BANK, IBNK).
- **Queries**:
  1. irrevocable dynasty trust generation-skipping transfer tax GSTT exemption planning
  2. private wealth management asset location strategies taxable vs tax-advantaged accounts
  3. family office governance family constitution succession planning investment committee
  4. charitable remainder trust CRT vs donor-advised fund DAF tax deduction optimization
  5. grantor retained annuity trust GRAT IRC section 2702 zeroed-out estate freeze
  6. executive stock option compensation planning 10b5-1 predetermined selling plans
  7. private client life insurance placement private placement life insurance PPLI tax shield
  8. cross-border high-net-worth estate tax residency deemed domicile rules
  9. wealth preservation asset protection spendthrift trust offshore Nevis trust
  10. holistic goal-based wealth management financial planning Monte Carlo retirement longevity

#### Sector 98: Forensic Accounting & Anti-Fraud Auditing (`FORA`)
- **Inclusion**: Corporate accounting book fraud investigations, Benford's Law distribution analysis, embezzlement discovery, and anti-money laundering (AML) forensic tracing.
- **Exclusion**: Exclude routine annual tax return filings or IT network server firewall auditing (route to TAX, SEC).
- **Queries**:
  1. Benford law first digit frequency analysis forensic detection of manipulated invoices
  2. forensic accounting detecting channel stuffing and premature revenue recognition fraud
  3. anti-money laundering AML transaction monitoring smurfing structuring detection rules
  4. investigating vendor ghost employees kickbacks corporate bank reconciliation audit
  5. forensic data analytics finding round sum manual journal entries at fiscal year end
  6. tracing hidden offshore beneficial ownership corporate registries shell companies
  7. FCPA Foreign Corrupt Practices Act third-party intermediary bribery compliance audit
  8. reconstructing destroyed or altered accounting financial ledgers digital database logs
  9. expert witness forensic accounting report economic damages loss calculation methodology
  10. fraud triangle pressure opportunity rationalization forensic interview techniques

#### Sector 99: Corporate Taxation & Transfer Pricing (`TAX`)
- **Inclusion**: Commercial for-profit corporate taxation, multinational transfer pricing, cross-border corporate tax treaties, and commercial corporate income tax liability.
- **Exclusion**: Exclude non-profit 501(c)(3) tax-exempt status compliance, public charity reporting, and philanthropic endowment governance (route to NPM).
- **Queries**:
  1. OECD BEPS Pillar One and Pillar Two global minimum corporate tax 15 percent rule
  2. transfer pricing comparable uncontrolled price CUP method intercompany royalties
  3. corporate net operating loss NOL carryforward limitation IRC section 382 ownership change
  4. deferred tax asset DTA valuation allowance GAAP ASC 740 more-likely-than-not test
  5. cross-border permanent establishment PE risks under double tax treaties OECD Model
  6. corporate taxable income vs financial accounting EBITDA book-tax differences M-1 schedule
  7. value-added tax VAT carousel missing trader intra-community MTIC fraud prevention
  8. cost sharing agreement CSA transfer pricing qualified intangible development costs
  9. corporate cross-border debt thin capitalization earnings stripping interest limitation
  10. tax-free corporate reorganizations IRC section 368 Type A statutory merger requirements

#### Sector 100: Consumer Credit & Credit Risk Scoring (`CRED`)
- **Inclusion**: Consumer FICO credit scoring models, credit card debt underwriting, debt-to-income (DTI) thresholds, and loan delinquency collection workflows.
- **Exclusion**: Exclude institutional corporate bond defaults or international sovereign debt (route to FRSK, IBNK).
- **Queries**:
  1. FICO credit scoring model score factors payment history amounts owed length of history
  2. consumer debt-to-income DTI ratio front-end vs back-end qualified mortgage rule
  3. credit bureau dispute verification Fair Credit Reporting Act FCRA 30-day investigation
  4. credit risk transition matrix Markov chain consumer credit rating migration
  5. consumer revolving credit line utilization rate impact on credit score trajectory
  6. vintage loss curve analysis cumulative net charge-off forecasting by origination year
  7. alternative data credit scoring rent utility payments machine learning underwriting
  8. Truth in Lending Act TILA Regulation Z annual percentage rate APR finance charge disclosure
  9. fair lending compliance testing disparate impact Home Mortgage Disclosure Act HMDA
  10. consumer debt collection recovery curve statute of limitations charged-off debt portfolio

#### Sector 101: Development Economics & Microfinance (`DEVN`)
- **Inclusion**: Rural community micro-loans, peer-lending village circles, poverty headcount alleviation indexes, and conditional cash assistance programs.
- **Exclusion**: Exclude Wall Street private equity buyouts or central bank quantitative easing (route to VCPE, CENT).
- **Queries**:
  1. randomized controlled trials RCTs in development economics Esther Duflo methodology
  2. joint liability lending group lending model peer monitoring microfinance repayment
  3. conditional cash transfers CCT school attendance child nutrition impact evaluation
  4. measuring poverty headcount ratio vs multidimensional poverty index MPI Alkire-Foster
  5. microfinance institution MMI portfolio at risk PAR-30 financial sustainability ratio
  6. poverty traps non-linear wealth dynamics asset thresholds low equilibrium
  7. informal rural credit markets moneylenders interlinked contracts sharecropping
  8. remittances economic impact on household consumption and rural economic growth
  9. institutional economics Daron Acemoglu inclusive vs extractive political institutions
  10. agricultural microinsurance index-based weather rainfall deficit insurance smallholders

#### Sector 102: Sustainable Finance & ESG Investing (`ESGF`)
- **Inclusion**: Green bond issuance certification, corporate ESG rating benchmarks, sustainability disclosures (TCFD), and impact fund capital allocation.
- **Exclusion**: Exclude environmental soil chemical remediation or direct air carbon scrubbers (route to REMD, CCUS).
- **Queries**:
  1. green bond principles ICMA second party opinion verification and green taxonomy
  2. Task Force on Climate-related Financial Disclosures TCFD governance scenario metrics
  3. EU Sustainable Finance Disclosure Regulation SFDR Article 8 vs Article 9 fund criteria
  4. ESG rating agency methodology divergence MSCI vs Sustainalytics correlation issues
  5. carbon footprint portfolio carbon intensity Scope 1 2 and 3 emissions accounting
  6. sustainability-linked bonds SLB key performance indicators KPI step-up coupon rate
  7. shareholder engagement proxy voting proxy advisory ESG shareholder resolutions
  8. measuring corporate greenwashing regulatory enforcement and fund labeling rules
  9. social impact investing social return on investment SROI calculation methodology
  10. transition finance financing high emitting corporate industrial decarbonization pathways

### Agriculture, Food & Life Sciences

#### Sector 103: Agronomy & Field Crop Science (`AGRN`)
- **Inclusion**: Broad-acre field crop rotation (corn/wheat/soy), agricultural seed genetics, NPK crop fertilization regimes, and harvest yield optimization.
- **Exclusion**: Exclude fundamental soil horizon pedology, soil mineral cation-exchange testing, and soil erosion contour physics (route to SOIL).
- **Queries**:
  1. corn hybrid relative maturity planting population density bushels per acre
  2. soybean nodulation Bradyrhizobium japonicum nitrogen fixation soil pH requirements
  3. winter wheat vernalization tiller development and nitrogen topdress timing
  4. crop rotation corn soybean wheat soil organic matter disease cycle disruption
  5. herbicides weed resistance management rotating glyphosate with glufosinate dicamba
  6. drought tolerant crop breeding molecular markers quantitative trait loci QTL
  7. starter fertilizer in-furrow phosphorus placement root development cold soils
  8. cotton boll retention flowering stage heat stress defoliation timing guidelines
  9. canola seed pod shatter resistance harvesting swathing vs direct cutting
  10. calculating growing degree days GDD corn tasseling silking physiological maturity

#### Sector 104: Livestock Management & Animal Husbandry (`LIVE`)
- **Inclusion**: Beef and dairy cattle herd nutrition, swine feeding operations, poultry broiler management, and livestock selective breeding.
- **Exclusion**: Exclude clinical veterinary surgeries for household pets or commercial dairy milk bottling (route to VET, DAIR).
- **Queries**:
  1. dairy cow total mixed ration TMR neutral detergent fiber NDF energy density
  2. beef cattle feedlot average daily gain ADG and feed conversion ratio FCR
  3. swine breeding parity structure sow farrowing crate heat detection protocols
  4. broiler poultry chicken house ventilation static pressure tunnel cooling
  5. ruminant enteric methane reduction dietary seaweed Asparagopsis taxiformis supplementation
  6. livestock artificial insemination semen cryopreservation thawing estrus synchronization
  7. dairy cattle automated milking systems AMS robotic stall voluntary visits
  8. feedlot cattle acidosis subacute ruminal acidosis SARA buffer sodium bicarbonate
  9. sheep flock lambing jug pens colostrum intake hypothermia prevention
  10. genomic selection in dairy cattle breeding lifetime net merit NM dollars

#### Sector 105: Aquaculture & Commercial Fisheries (`AQUA`)
- **Inclusion**: Recirculating aquaculture systems (RAS) for fish, marine shrimp farming ponds, fishmeal nutritional feeds, and commercial net-pen harvesting.
- **Exclusion**: Exclude wild oceanographic coral ecosystem modeling or naval boat propulsion (route to OCEN, MARN).
- **Queries**:
  1. recirculating aquaculture systems RAS biofilter nitrification ammonia removal kinetics
  2. marine shrimp Litopenaeus vannamei biofloc nursery tank carbon-to-nitrogen ratio
  3. salmon aquaculture sea lice Lepeophtheirus salmonis thermal delousing hydrogen peroxide
  4. fishmeal replacement in aquaculture feed insect black soldier fly meal digestibility
  5. dissolved oxygen monitoring aeration paddlewheel sizing intensive fish ponds
  6. commercial marine fishery maximum sustainable yield MSY biomass dynamic models
  7. oyster mariculture triploid seed spat longline floating bag cultivation
  8. trout raceway fish stocking density water exchange flow rate oxygen consumption
  9. fish health viral hemorrhagic septicemia VHS vaccination bath immersion
  10. bycatch reduction devices BRD turtle excluder devices TED in shrimp trawls

#### Sector 106: Horticulture & Greenhouse Cultivation (`HORT`)
- **Inclusion**: Controlled-environment greenhouses, hydroponic nutrient solutions, ornamental nursery plants, and automated fruit/vegetable cultivation.
- **Exclusion**: Exclude open-field broad-acre grain crop farming (route to AGRN).
- **Queries**:
  1. greenhouse tomato hydroponic rockwool Dutch bucket electrical conductivity EC steering
  2. controlled environment agriculture CEA supplemental LED lighting daily light integral DLI
  3. hydroponic nutrient solution Hoagland formula nutrient uptake tomatoes peppers
  4. ornamental plant propagation stem cuttings IBA rooting hormone concentration
  5. greenhouse automated shade cloth thermal curtain heating energy conservation
  6. strawberry vertical indoor aeroponic farming crown spacing runner pruning
  7. nursery container potting substrate peat moss perlite pine bark water retention
  8. orchard apple tree high-density spindle trellis pruning rootstock M9 vigor
  9. biological control in greenhouses Encarsia formosa parasitic wasp for whiteflies
  10. carbon dioxide CO2 enrichment in commercial greenhouses ppm levels yield boost

#### Sector 107: Precision Agriculture & Digital AgTech (`AGTK`)
- **Inclusion**: Precision agricultural farm scouting, satellite NDVI vegetative index mapping, GPS-guided variable-rate tractor seeding, and agricultural drone spraying.
- **Exclusion**: Exclude core general-purpose computer vision algorithms, facial recognition, and non-agricultural video segmentation (route to CVIS).
- **Queries**:
  1. satellite normalized difference vegetation index NDVI in-season crop vigor scouting
  2. variable rate technology VRT prescription fertilizer maps soil grid sampling
  3. agricultural drone multispectral imaging mapping weed patches in corn fields
  4. RTK GPS auto-steer tractor guidance sub-inch accuracy field pass-to-pass overlap
  5. combine harvester yield monitor sensor calibration moisture impact plate cleaning
  6. soil moisture sensor capacitance probes wireless telemetry irrigation scheduling
  7. farm management information system FMIS shapefile prescription export ISOBUS
  8. computer vision agricultural sprayer targeted weed spot spraying green on brown
  9. autonomous electric farm tractor field navigation boundary obstacle detection
  10. crop canopy temperature infrared radiometer crop water stress index CWSI

#### Sector 108: Plant Pathology & Crop Protection (`PLNT`)
- **Inclusion**: Crop fungal rusts and blights, viral agricultural vectors, synthetic agrochemical fungicides/herbicides, and integrated pest management (IPM).
- **Exclusion**: Exclude human infectious pathology or beneficial pollinating bee colony care (route to EPID, ENTO).
- **Queries**:
  1. corn tar spot Phyllachora maydis infection cycle strobilurin fungicide timing
  2. soybean cyst nematode Heterodera glycines soil egg count HG type resistance
  3. wheat stripe rust Puccinia striiformis airborne spore dispersal resistant cultivars
  4. bacterial leaf scorch Xylella fastidiosa insect vector xylem vessel occlusion
  5. integrated pest management IPM action thresholds economic injury level EIL
  6. fungicide resistance action committee FRAC mode of action rotation guidelines
  7. late blight Phytophthora infestans potato tomato disease forecasting Wallin model
  8. plant systemic acquired resistance SAR salicylic acid signaling pathway
  9. apple scab Venturia inaequalis ascospore release Mills infection periods
  10. soilborne Fusarium oxysporum vascular wilt biological Trichoderma inoculation

#### Sector 109: Soil Science & Agricultural Pedology (`SOIL`)
- **Inclusion**: Pedological soil horizon profiles, cation-exchange capacity (CEC), soil microbial biomass, and agricultural erosion contour terracing.
- **Exclusion**: Exclude commercial crop planting schedules, grain harvest optimization, and seed hybridization genetics (route to AGRN).
- **Queries**:
  1. soil horizon profile A B C master horizons clay illuviation argillic horizon
  2. cation exchange capacity CEC calculation sum of exchangeable bases Ca Mg K Na
  3. soil water retention curve matric potential field capacity wilting point
  4. soil microbial biomass carbon and nitrogen chloroform fumigation extraction
  5. soil aggregate stability wet sieving mean weight diameter organic binding
  6. soil acidification nitrification fertilizer induced lime requirement SMP buffer
  7. phosphorus fixation in acidic soils aluminum iron phosphate precipitation
  8. soil salinity measurement electrical conductivity saturated paste extract ECe
  9. soil erosion universal soil loss equation USLE R K LS C P factors calculation
  10. pedological soil classification USDA soil taxonomy order level Mollisols vs Ultisols

#### Sector 110: Food Processing & Preservation Technology (`FOOD`)
- **Inclusion**: Industrial thermal pasteurization, high-pressure food processing (HPP), freeze-drying, modified atmosphere packaging, and canning sterilization.
- **Exclusion**: Exclude restaurant commercial kitchen cooking or human dietary meal planning (route to REST, NUTR).
- **Queries**:
  1. high pressure processing HPP cold pasteurization bacterial vegetative cell inactivation
  2. industrial aseptic canning commercial sterility thermal death time F0 value
  3. spray drying dairy milk powder inlet outlet air temperature cyclone efficiency
  4. freeze drying lyophilization sublimation chamber vacuum and ice condenser temperature
  5. modified atmosphere packaging MAP oxygen carbon dioxide gas ratio shelf life
  6. extrusion cooking twin screw extruder texturized soy protein screw shear configuration
  7. continuous ultra-high temperature UHT milk sterilization indirect tubular heat exchanger
  8. food freezing blast freezer ice crystal nucleation size cellular structural damage
  9. membrane separation ultrafiltration whey protein concentrate concentration factor
  10. food irradiation cobalt-60 electron beam sprout inhibition microbial decontamination

#### Sector 111: Food Safety & Regulatory Quality Assurance (`FSQT`)
- **Inclusion**: Hazard Analysis Critical Control Point (HACCP) plans, foodborne pathogen culturing (Salmonella/Listeria), allergen testing, and FDA sanitation audits.
- **Exclusion**: Exclude consumer cooking recipe design or raw field tractor operations (route to REST, AGMC).
- **Queries**:
  1. HACCP hazard analysis critical control point 7 principles plan documentation
  2. Listeria monocytogenes environmental swabbing zone 1 2 3 4 in food processing plants
  3. Salmonella enterica rapid PCR screening validation in poultry processing facilities
  4. food allergen preventive controls cross-contact cleaning sanitation validation ELISA
  5. FDA Food Safety Modernization Act FSMA preventive controls qualified individual PCQI
  6. clean-in-place CIP caustic soda wash and acid rinse cycle time temperature titration
  7. mycotoxin testing aflatoxin B1 and deoxynivalenol DON in grain shipments strip test
  8. ISO 22000 food safety management system prerequisite programs PRPs audit checklist
  9. metal detector and X-ray inspection critical limit testing ferrous non-ferrous stainless
  10. microbiological criteria Aerobic Plate Count APC and coliform indicator testing

#### Sector 112: Dairy Science & Milk Processing (`DAIR`)
- **Inclusion**: Raw milk homogenization, centrifugal cream skimming, cheese curd coagulation, whey protein ultrafiltration, and yogurt culture incubation.
- **Exclusion**: Exclude farm live cattle breeding or barley beer brewing (route to LIVE, BREW).
- **Queries**:
  1. bovine milk protein casein micelle structure kappa-casein stabilization calcium phosphate
  2. rennet induced milk coagulation chymosin enzyme cleavage para-kappa-casein curd
  3. cheese manufacturing cheddarization process curd milling salting and aging proteolysis
  4. centrifugal milk clarifier cream separator fat standardization calculation Pearson square
  5. whey protein isolate WPI cross-flow microfiltration diafiltration fat removal
  6. yogurt culture Streptococcus thermophilus and Lactobacillus bulgaricus symbiosis acidification
  7. butter churning phase inversion oil-in-water to water-in-oil emulsion buttermilk separation
  8. ice cream mix formulation freezing point depression overrun percentage overrun
  9. milk fat globule membrane MFGM structural stability homogenization shear forces
  10. evaporated and condensed milk vacuum pan boiling thermal Maillard browning prevention

#### Sector 113: Brewing, Fermentation & Distilling Science (`BREW`)
- **Inclusion**: Beverage brewing science, malted barley mashing kinetics, brewer's yeast (Saccharomyces) fermentation, hop boiling, and potable spirit distillation.
- **Exclusion**: Exclude commercial bioethanol fuels, biodiesel transesterification, and industrial energy biomass processing (route to BIOE).
- **Queries**:
  1. barley malt mashing enzyme kinetics alpha-amylase and beta-amylase temperature rests
  2. hop alpha-acid isomerisation into iso-alpha-acids wort boiling IBU calculation
  3. brewer yeast Saccharomyces cerevisiae vs pastorianus fermentation temperature diacetyl rest
  4. whiskey grain mash fermentation pot still vs continuous column wash distillation
  5. spontaneous lambic fermentation Brettanomyces yeast and Pediococcus lactic bacteria
  6. beer haze formation polyphenol protein complexation chill haze silica hydrogel fining
  7. yeast pitching rate calculation cells per milliliter per degree Plato viability staining
  8. wort aeration dissolved oxygen requirement yeast sterol ergosterol synthesis
  9. dry hopping aroma extraction volatile terpene myrcene humulene linalool mass transfer
  10. distillery spirit aging charred white oak barrel lignin vanillin tannin extraction

#### Sector 114: Human Nutrition & Dietetics (`NUTR`)
- **Inclusion**: Macronutrient caloric metabolism, essential dietary vitamin/mineral absorption, nutritional clinical deficiencies, and evidence-based dietary planning.
- **Exclusion**: Exclude food factory industrial canning or endocrine pharmaceutical diabetes medications (route to FOOD, ENDO).
- **Queries**:
  1. macronutrient dietary distribution carbohydrate protein fat metabolic energy calculation
  2. essential amino acid scoring protein digestibility corrected amino acid score PDCAAS
  3. dietary fiber soluble vs insoluble short chain fatty acid fermentation microbiome
  4. vitamin D3 cholecalciferol 25-hydroxyvitamin D serum levels and bone calcium absorption
  5. iron bioavailability heme vs non-heme dietary ascorbic acid enhancement phytate inhibition
  6. clinical nutrition enteral feeding tube formula osmolarity caloric density calculations
  7. ketogenic diet biochemical ketogenesis beta-hydroxybutyrate serum level monitoring
  8. dietary sodium potassium ratio DASH diet systolic blood pressure reduction
  9. glycemic index GI vs glycemic load GL postprandial glucose response curve
  10. maternal folate intake neural tube defect prevention periconceptional supplementation

#### Sector 115: Alternative Proteins & Cellular Agriculture (`ALTP`)
- **Inclusion**: Cultivated meat bioreactor cellular proliferation, textured plant-based protein extrusion, and precision mycelium fungal fermentation.
- **Exclusion**: Exclude traditional livestock ranching or standard food safety auditing (route to LIVE, FSQT).
- **Queries**:
  1. cultivated meat stirred-tank bioreactor microcarrier bead cell attachment surface area
  2. serum-free media formulation for bovine muscle satellite cell proliferation cost reduction
  3. high moisture meat extrusion HMME plant protein fibrous meat texture anisotropic index
  4. precision fermentation recombinant bovine beta-lactoglobulin whey protein Pichia pastoris
  5. mycoprotein Fusarium venenatum continuous fermentation mycelium harvesting RNA reduction
  6. algal protein spirulina Chlorella cell wall mechanical disruption protein yield
  7. edible scaffolds for cultured meat plant-based textured vegetable collagen alginate
  8. flavor masking of beany off-notes in pea protein isolate using enzymatic treatment
  9. life cycle assessment LCA comparing cultured meat carbon footprint with conventional beef
  10. regulatory approval dossier novel foods cell-cultivated chicken FDA and USDA inspection

#### Sector 116: Veterinary Medicine & Animal Health (`VET`)
- **Inclusion**: Veterinary clinical surgical procedures, domestic animal pharmacology, veterinary vaccination schedules, and animal disease diagnostics.
- **Exclusion**: Exclude human clinical healthcare or industrial farm meat packing (route to MED, FOOD).
- **Queries**:
  1. canine cruciate ligament rupture tibial plateau leveling osteotomy TPLO surgical technique
  2. feline chronic kidney disease IRIS staging proteinuria and phosphate binder therapy
  3. equine colic clinical triage nasogastric reflux evaluation and exploratory laparotomy
  4. canine parvovirus intensive inpatient supportive fluid therapy and maropitant
  5. bovine respiratory disease BRD complex viral and bacterial pathogens tulathromycin
  6. veterinary anesthesia canine propofol induction and isoflurane maintenance monitoring
  7. zoonotic rabies post-exposure prophylaxis protocol domestic animal bite quarantine
  8. companion animal dental prophylaxis subgingival scaling ultrasonic root planing
  9. equine lameness examination flexion tests regional diagnostic nerve blocks
  10. veterinary oncology canine lymphoma multi-agent CHOP chemotherapy protocol

#### Sector 117: Agroforestry & Regenerative Agriculture (`AGRF`)
- **Inclusion**: Alley-cropping agricultural trees with field grains, perennial no-till soil carbon sequestration, multi-species cover cropping, and silvopasture.
- **Exclusion**: Exclude commercial industrial monoculture clear-cut timber logging (route to FORE).
- **Queries**:
  1. alley cropping hardwood black walnut trees with winter cereal grains spacing layout
  2. silvopasture integration managed rotational livestock cattle grazing under timber canopy
  3. windbreak shelterbelt design aerodynamic wind speed reduction leeward microclimate
  4. perennial cover cropping multi-species blend no-till crimper roller weed suppression
  5. regenerative farming soil carbon sequestration measurement soil organic carbon stock
  6. riparian forest buffer multispecies zones water quality agricultural runoff filtration
  7. forest farming non-timber forest products shade ginseng and shiitake mushroom log culture
  8. holistic planned grazing herd animal impact soil trampling vegetative rest periods
  9. mycorrhizal fungi network soil hyphal length glomalin production in no-till fields
  10. tropical agroforestry multistrata shade coffee cacao organic agroecosystem biodiversity

#### Sector 118: Agricultural Entomology & Apiculture (`ENTO`)
- **Inclusion**: Honeybee (Apis mellifera) apiary management, commercial crop pollination services, and beneficial insect predator rearing.
- **Exclusion**: Exclude synthetic chemical insecticide spraying or human vector epidemiology (route to PLNT, EPID).
- **Queries**:
  1. honeybee Apis mellifera Varroa destructor mite monitoring alcohol wash threshold oxalic acid
  2. commercial almond crop pollination contract stocking rates hives per acre colony strength
  3. honeybee queen rearing Doolittle grafting method larval age queen cell acceptance
  4. colony collapse disorder CCD pesticide neonicotinoid exposure sub-lethal foraging impacts
  5. beneficial predatory mites Phytoseiulus persimilis greenhouse biological control two-spotted spider mite
  6. integrated insect pest monitoring pheromone delta traps degree-day phenology modeling
  7. honey extraction centrifugal honey extractor moisture content refractometer testing
  8. native pollinator bumblebees Bombus impatiens commercial buzz pollination of tomatoes
  9. American foulbrood Paenibacillus larvae spore infection quarantine and antibiotic treatment
  10. honeybee winter cluster thermoregulation honey consumption moisture ventilation

#### Sector 119: Agricultural Cold Chain & Perishable Logistics (`COLD`)
- **Inclusion**: Intermodal refrigerated reefer containers, harvest rapid hydro-cooling facilities, transit temperature monitoring, and produce shelf-life preservation.
- **Exclusion**: Exclude non-perishable dry container ocean shipping or parcel home delivery (route to FRGT, LMLOG).
- **Queries**:
  1. intermodal refrigerated container reefer controlled atmosphere CA oxygen CO2 levels
  2. postharvest forced-air cooling 7/8ths cooling time curve fresh berry packing
  3. ethylene gas scrubbing potassium permanganate filters commercial fruit cold storage
  4. cold chain temperature data logger continuous monitoring compliance HACCP audit
  5. refrigerated transport heat ingress thermal insulation K-value trailer door seal inspection
  6. fresh produce chilling injury symptom development storage temperature lower thresholds
  7. hydrocooling leafy greens water chlorination sanitation postharvest disease control
  8. vacuum cooling of iceberg lettuce rapid flash evaporation core temperature pull-down
  9. perishable shelf-life Arrhenius kinetic quality degradation temperature abuse model
  10. last-mile refrigerated food delivery insulated thermal liner dry ice phase change eutectic plates

#### Sector 120: Agricultural Machinery & Irrigation Equipment (`AGMC`)
- **Inclusion**: Combine harvester threshing mechanics, agricultural tractor power take-off (PTO), center-pivot irrigation rigs, and agricultural drip emitter valves.
- **Exclusion**: Exclude digital farm software satellite maps or municipal sewage pumps (route to AGTK, WWTR).
- **Queries**:
  1. combine harvester rotor threshing separation loss concave clearance calibration
  2. center-pivot irrigation system nozzle package low elevation spray application LESA
  3. agricultural tractor hydraulic three-point hitch draft control load sensing pump
  4. drip irrigation emitter pressure compensating PC diaphragm flow rate labyrinth channel
  5. rotary disk mower conditioner roll vs flail conditioner hay drying field curing
  6. planter vacuum seed meter singulation percentage double and skip diagnostic
  7. variable displacement axial piston pump in agricultural tractor hydrostatic transmission
  8. agricultural irrigation pump diesel vs electric motor operating cost total dynamic head TDH
  9. sprayer boom height active ultrasonic sensor control spray droplet drift reduction
  10. heavy agricultural machinery soil compaction axle load tire inflation pressure radial tires

#### Sector 121: Viticulture & Enology (`VITI`)
- **Inclusion**: Grapevine trellis pruning, vineyard terroir climate monitoring, wine grape grape must fermentation, oak barrel maturation, and wine fining.
- **Exclusion**: Exclude barley beer mashing or grain spirit whiskey distilling (route to BREW).
- **Queries**:
  1. grapevine canopy microclimate VSP vertical shoot positioning sunlight cluster exposure
  2. wine grape berry ripening sugar Brix titratable acidity and phenolic maturity
  3. malolactic fermentation MLF Oenococcus oeni malic acid to lactic acid conversion chromatography
  4. red wine maceration pump-over remontage vs punch-down pigeage tannin extraction
  5. French oak vs American oak barrel maturation lactones vanillin volatile phenol extraction
  6. white wine cold stabilization potassium bitartrate crystallization seed contact method
  7. grapevine phylloxera Daktulosphaira vitifoliae resistant American rootstocks 110R vs SO4
  8. wine sulfur dioxide SO2 molecular free SO2 antioxidant microbial stabilization calculation
  9. wine fining agents bentonite protein heat stabilization gelatin egg white tannin reduction
  10. botrytis cinerea noble rot vs bunch rot dessert wine sweet harvest concentration

#### Sector 122: Flavor Chemistry & Food Sensory Analysis (`FLAV`)
- **Inclusion**: Volatile aroma compound gas chromatography (GC-MS), food taste receptor binding chemistry, trained sensory evaluation panels, and flavor synthesis.
- **Exclusion**: Exclude basic factory canning lines or human clinical malnutrition therapy (route to FOOD, NUTR).
- **Queries**:
  1. gas chromatography-mass spectrometry GC-MS olfactory detection port flavor compound identification
  2. Maillard reaction aroma precursors Strecker degradation alkylpyrazines in roasted foods
  3. trained sensory evaluation descriptive analysis QDA quantitative descriptive analysis radar plots
  4. triangle test sensory difference testing statistical binomial distribution significance
  5. flavor compound odor activity value OAV calculation odor threshold in water vs oil matrix
  6. lipid oxidation rancidity hexanal volatile marker secondary oxidation products TBA test
  7. taste receptor cells TRPM5 signaling sweet bitter and umami receptor heterodimers
  8. solid-phase microextraction SPME fiber coating extraction of food volatile headspace
  9. essential oil citrus cold pressing limonene oxidation and flavor stability
  10. flavor encapsulation spray drying maltodextrin gum arabic core-to-wall retention ratio

### Fundamental Sciences & Mathematics

#### Sector 123: Astrophysics & Observational Cosmology (`ASTRO`)
- **Inclusion**: Stellar nucleosynthesis, galactic redshift calculations, cosmic microwave background, black hole event horizons, and radio astronomy.
- **Exclusion**: Exclude aerospace rocket thruster propulsion or planetary rover mineralogy (route to AERO, PLAN).
- **Queries**:
  1. cosmic microwave background CMB power spectrum temperature angular acoustic peaks Planck
  2. stellar nucleosynthesis triple-alpha carbon burning Chandrasekhar mass limit white dwarfs
  3. gravitational wave detection laser interferometer LIGO chirp signal binary black hole merger
  4. Hubble-Lemaitre law cosmological constant dark energy equation of state w parameter
  5. supermassive black hole event horizon shadow synchrotron radiation Event Horizon Telescope
  6. neutron star equation of state Tolman-Oppenheimer-Volkoff limit gravitational collapse
  7. baryon acoustic oscillations BAO sound horizon scale large scale galaxy clustering
  8. pulsar timing arrays microhertz stochastic gravitational wave background detection
  9. type Ia supernovae light curve stretch factor standardized candle distance modulus
  10. interstellar medium dust extinction curve reddening color excess calculation

#### Sector 124: Quantum Mechanics & Subatomic Particle Physics (`PART`)
- **Inclusion**: Fundamental subatomic particles, Standard Model quarks and leptons, high-energy particle accelerator collisions, quantum field theory, and particle decay cross-sections.
- **Exclusion**: Exclude synthetic quantum computing devices, qubit hardware architectures, quantum logic gates, and quantum algorithm compilation (route to QBIT).
- **Queries**:
  1. Higgs boson production mechanism gluon fusion cross section and diphoton decay channel
  2. Standard Model electroweak symmetry breaking Glashow-Weinberg-Salam model W and Z bosons
  3. quantum chromodynamics QCD asymptotic freedom color charge confinement quark gluon plasma
  4. neutrino oscillation PMNS matrix mixing angles mass squared differences KamLAND
  5. particle accelerator synchrotrons beam luminosity RF cavity bunch acceleration CERN LHC
  6. CP violation in neutral B-meson and K-meson decays CKM matrix phase
  7. quantum electrodynamics QED anomalous magnetic dipole moment of the muon g-2
  8. Feynman diagram evaluation loop integrals dimensional regularization Ward identity
  9. deep inelastic scattering DIS structure functions parton distribution functions PDFs
  10. dark matter direct detection WIMP-nucleon elastic scattering cross-section liquid xenon

#### Sector 125: Condensed Matter Physics & Solid-State Theory (`COND`)
- **Inclusion**: Superconductivity BCS theory, topological insulators, electron energy band structures, and Bose-Einstein condensates.
- **Exclusion**: Exclude industrial commercial cleanroom microchip fabrication (route to SEMI).
- **Queries**:
  1. Bardeen-Cooper-Schrieffer BCS theory of superconductivity Cooper pair gap equation
  2. quantum Hall effect topological Chern numbers Landau level quantization edge states
  3. topological insulators Z2 topological invariant spin-orbit coupling Dirac surface state
  4. Bose-Einstein condensation in dilute atomic gases Gross-Pitaevskii equation
  5. high-temperature cuprate superconductors d-wave pairing pseudogap phase diagram
  6. Bloch theorem electronic band structure tight-binding model Brillouin zone dispersion
  7. Hubbard model strongly correlated electrons Mott insulator to metal transition
  8. ferromagnetism Heisenberg exchange interaction spin waves magnons dispersion relation
  9. Fermi liquid theory Landau quasiparticle effective mass and zero sound propagation
  10. graphene massless Dirac fermions Klein tunneling linear dispersion relation

#### Sector 126: Organic Chemistry & Molecular Synthesis (`ORGC`)
- **Inclusion**: Carbon-carbon bond retrosynthetic analysis, nucleophilic addition/substitution mechanisms, chiral enantiomer catalysts, and organometallics.
- **Exclusion**: Exclude transition metal coordination minerals or biological cell apoptosis (route to INOR, CELL).
- **Queries**:
  1. enantioselective asymmetric catalysis Noyori asymmetric hydrogenation chiral BINAP ligand
  2. cross-coupling reactions Suzuki-Miyaura palladium oxidative addition reductive elimination
  3. retrosynthetic analysis strategic disconnection core functional group interconversion FGI
  4. Sharpless asymmetric epoxidation allylic alcohols titanium tetraisopropoxide tartrate
  5. nucleophilic substitution SN1 vs SN2 reaction kinetics solvent dielectric effect
  6. Diels-Alder [4+2] cycloaddition frontier molecular orbital FMO HOMO LUMO symmetry
  7. total synthesis complex natural products macrolide macrocyclization Evans aldol
  8. protecting group strategies tert-butyldimethylsilyl TBDMS deprotection tetrabutylammonium fluoride
  9. C-H bond functionalization transition metal catalyzed directed ortho-arylation
  10. hypervalent iodine reagents Dess-Martin periodinane alcohol oxidation mechanism

#### Sector 127: Inorganic Chemistry & Coordination Complexes (`INOR`)
- **Inclusion**: Transition metal ligand field theory, coordination complex isomerism, crystal lattice thermodynamics, and bioinorganic metalloenzymes.
- **Exclusion**: Exclude hydrocarbon synthetic chemistry or commercial mining excavation (route to ORGC, MINE).
- **Queries**:
  1. crystal field theory octahedral vs tetrahedral d-orbital splitting 10 Dq parameters
  2. Jahn-Teller theorem tetragonal distortion high-spin d9 copper(II) complexes
  3. Tanabe-Sugano diagrams electronic absorption spectra transition metal complexes
  4. metal-organic frameworks MOFs secondary building units pore volume gas storage
  5. organometallic oxidative addition migratory insertion Wilkinson catalyst hydrogenation
  6. coordination chemistry chelate effect enthalpy and entropy thermodynamic stability constants
  7. bioinorganic chemistry nitrogenase FeMo-cofactor dinitrogen biological reduction mechanism
  8. polyoxometalates Keggin structure synthesis redox polyanion electrochemistry
  9. lanthanide contraction ionic radii trivalent ions luminescence f-f transition rules
  10. inorganic solid-state perovskite ABO3 crystal structure octahedral tilting tolerance factor

#### Sector 128: Physical Chemistry & Chemical Thermodynamics (`PCHM`)
- **Inclusion**: Chemical reaction activation kinetics, Gibbs free energy equilibrium equations, molecular quantum spectroscopy, and phase transitions.
- **Exclusion**: Exclude industrial chemical factory distillation sizing or food pasteurization (route to CHEME, FOOD).
- **Queries**:
  1. chemical reaction kinetics transition state theory Eyring equation activation enthalpy entropy
  2. Gibbs free energy of reaction van 't Hoff equation temperature dependence equilibrium constant
  3. molecular rotational-vibrational spectroscopy harmonic oscillator Morse potential P and R branches
  4. surface chemistry Langmuir vs BET adsorption isotherms monolayer vs multilayer
  5. Debye-Huckel theory of strong electrolytes ionic strength activity coefficient calculation
  6. quantum molecular orbital calculations Hartree-Fock self-consistent field SCF equations
  7. photochemistry Jablonski diagram fluorescence phosphorescence intersystem crossing rate
  8. ultrafast pump-probe laser spectroscopy femtosecond transient absorption molecular dynamics
  9. Marcus theory of electron transfer reorganization energy solvent polarization barrier
  10. electrochemistry Butler-Volmer equation exchange current density overpotential Tafel plot

#### Sector 129: Biochemistry & Molecular Biophysics (`BCHM`)
- **Inclusion**: Enzyme Michaelis-Menten kinetics, protein tertiary structure folding, cellular ATP hydrolysis pathways, and lipid bilayer permeability.
- **Exclusion**: Exclude clinical bedside patient drug administration or macro human organ diseases (route to PHAR, MED).
- **Queries**:
  1. enzyme kinetics Michaelis-Menten derivation Lineweaver-Burk double reciprocal plot
  2. protein folding thermodynamics free energy landscape Levinthal paradox chaperone GroEL
  3. mitochondrial oxidative phosphorylation electron transport chain chemiosmotic ATP synthesis
  4. glycolysis regulation phosphofructokinase-1 PFK-1 allosteric effectors AMP ATP citrate
  5. X-ray crystallography protein structure determination phase problem anomalous dispersion
  6. cryo-electron microscopy single particle analysis resolution gold standard FSC 0.143
  7. nuclear magnetic resonance NMR HSQC 2D protein backbone resonance assignment
  8. isothermal titration calorimetry ITC binding affinity stoichiometry enthalpy entropy
  9. signal transduction G-protein coupled receptors GPCR heterotrimeric G-protein activation
  10. DNA topoisomerases mechanism catalytic tyrosine cleavage linking number change

#### Sector 130: Cellular & Developmental Biology (`CELL`)
- **Inclusion**: Mitotic and meiotic cell division, intracellular organelle vesicle trafficking, stem cell embryogenesis differentiation, and apoptotic signaling.
- **Exclusion**: Exclude single-celled bacterial infection outbreaks or macro human clinical oncology (route to MICR, ONC).
- **Queries**:
  1. mitotic spindle assembly checkpoint kinetochore microtubule attachment Mad2 BubR1
  2. intracellular vesicle trafficking clathrin-coated vesicles SNARE complex membrane fusion
  3. extracellular matrix focal adhesions integrin signaling focal adhesion kinase FAK
  4. apoptosis intrinsic mitochondrial pathway cytochrome c release apoptosome caspase activation
  5. embryonic stem cells pluripotency transcription factor network Oct4 Sox2 Nanog
  6. autophagy autophagosome biogenesis ATG proteins LC3 lipidation lysosomal degradation
  7. Notch signaling pathway lateral inhibition DSL ligand presenilin gamma-secretase cleavage
  8. Wnt beta-catenin destruction complex Axin APC GSK3 phosphorylation nuclear translocation
  9. nuclear pore complex nucleocytoplasmic transport importin exportin Ran-GTP gradient
  10. morphogen gradient formation sonic hedgehog SHH limb bud patterning French flag model

#### Sector 131: Microbiology & Virology (`MICR`)
- **Inclusion**: Bacterial peptidoglycan physiology, viral capsid assembly and replication cycles, plasmid conjugation, and antimicrobial resistance mechanisms.
- **Exclusion**: Exclude community-wide global infection rate statistical tracking (route to EPID).
- **Queries**:
  1. bacterial peptidoglycan cell wall biosynthesis transpeptidase penicillin binding proteins PBPs
  2. bacteriophage lytic vs lysogenic life cycle decision cI and Cro repressor lambda phage
  3. bacterial horizontal gene transfer conjugation F-plasmid sex pilus relaxosome
  4. antimicrobial resistance beta-lactamase enzyme classification carbapenemase NDM-1
  5. viral envelope glycoprotein fusion mechanism Class I vs Class II viral fusion
  6. retroviral reverse transcriptase RNA-dependent DNA polymerase integrase provirus integration
  7. bacterial biofilm formation extracellular polymeric substance EPS quorum sensing autoinducers
  8. bacterial endospore formation dipicolinic acid heat resistance sporulation sigma factors
  9. CRISPR-Cas bacterial adaptive immunity spacer acquisition protospacer adjacent motif PAM
  10. influenza A virus antigenic shift vs drift hemagglutinin neuraminidase reassortment

#### Sector 132: Genetics & Evolutionary Biology (`EVOL`)
- **Inclusion**: Population genetics, Darwinian natural selection, macro-evolutionary speciation, phylogenetic cladogram trees, and species allele frequency drift.
- **Exclusion**: Exclude human clinical patient genomics, CRISPR oncological therapies, and personalized medicine (route to GENO).
- **Queries**:
  1. Hardy-Weinberg equilibrium allele frequencies testing deviation from random mating
  2. molecular clock hypothesis neutral theory of molecular evolution Kimura synonymous rate
  3. phylogenetic tree reconstruction maximum likelihood vs Bayesian Markov chain Monte Carlo
  4. allopatric vs sympatric speciation geographic reproductive isolation barriers
  5. balancing selection sickle cell allele heterozygote advantage malaria resistance
  6. population genetics linkage disequilibrium decay and ancestral allele frequency shifts
  7. adaptive radiation morphological divergence Galápagos finch beaks Darwin
  8. horizontal gene transfer in prokaryotic evolution phylogenetic network reticulate trees
  9. epigenetic inheritance DNA methylation histone modifications transgenerational stability
  10. evolution of sexual reproduction Red Queen hypothesis parasite host coevolution

#### Sector 133: Geology & Earth Geophysics (`GEOL`)
- **Inclusion**: Plate tectonic subduction zones, earthquake seismic P-wave and S-wave propagation, continental drift, and sedimentary stratigraphic layering.
- **Exclusion**: Exclude civil tunnel construction shield machines or soil contour farming (route to GEOT, SOIL).
- **Queries**:
  1. plate tectonics Wadati-Benioff subduction zone seismic slab thermal modeling
  2. earthquake focal mechanism fault plane solutions double couple moment tensor P-wave first motion
  3. Earth mantle convection Rayleigh-Bénard thermal boundary layers D-double-prime layer
  4. paleomagnetism geomagnetic polarity reversals seafloor spreading magnetic anomalies
  5. sequence stratigraphy depositional systems tracts transgressive regressive cycles
  6. metamorphic facies series Barrow zones index minerals pelitic rock barometric pressure
  7. seismic tomography mantle plume low shear velocity provinces LLSVP beneath Africa Pacific
  8. structural geology fold classification Ramsay classification hinge line axial plane
  9. geochronology radiometric uranium-lead U-Pb zircon concordia diagram TIMS precision
  10. volcanic magma chamber differentiation fractional crystallization Bowen reaction series

#### Sector 134: Mineralogy & Igneous/Metamorphic Petrology (`MINR`)
- **Inclusion**: Silicate crystal lattice symmetry, igneous magma crystallization series, metamorphic rock foliation textures, and optical mineral microscopy.
- **Exclusion**: Exclude commercial open-pit ore mining extraction or materials metal alloy engineering (route to MINE, MATS).
- **Queries**:
  1. silicate mineral crystal structures nesosilicates inosilicates tectosilicates Si-O tetrahedra
  2. optical mineralogy petrographic thin sections interference colors Michel-Levy birefringence chart
  3. basalt magma crystallization ternary phase diagram forsterite diopside silica eutectic
  4. metamorphic granulite facies mineral assemblages orthopyroxene garnet thermobarometry
  5. feldspar solid solution albite anorthite orthoclase perthite exsolution lamellae
  6. X-ray diffraction XRD mineral phase identification Bragg law powder pattern matching
  7. Mohs hardness scale mineral scratch test cleavage planes fracture luster streak
  8. komatiite ultramafic volcanic rocks spinifex texture high magnesium mantle melting
  9. carbonatite igneous rocks rare earth element mineralization mantle carbon flux
  10. zeolite crystal cage structure dehydration ion-exchange molecular sieving

#### Sector 135: Paleontology & Geobiology (`PALEO`)
- **Inclusion**: Fossilized vertebrate taphonomy, stratigraphic index fossil biochronology, historical mass extinction boundaries, and prehistoric morphological anatomy.
- **Exclusion**: Exclude archaeological human civilizations or modern living wildlife species (route to ARCHY, OCEN).
- **Queries**:
  1. Cretaceous-Paleogene K-Pg boundary iridium anomaly shocked quartz bolide impact
  2. Ediacaran biota fossil impressions Avalon assemblage early multicellular organization
  3. Cambrian explosion Burgess Shale soft-bodied fossil preservation taphonomic pathways
  4. conodont elements biostratigraphy biozones thermal alteration index TAI
  5. dinosaur phylogenetic taxonomy Saurischia vs Ornithischia avian transitional forms
  6. Permian-Triassic mass extinction oceanic anoxia Siberian Traps flood basalts volcanism
  7. foraminifera stable isotope oxygen-18 paleotemperature paleoceanographic proxies
  8. trace fossils ichnology Cruziana vs Skolithos ichnofacies bathymetric indicators
  9. stromatolites fossilized cyanobacterial mats Archean Earth biogenic atmospheric oxygenation
  10. fossil amber inclusions Cretaceous resin morphological preservation of insects

#### Sector 136: Pure Mathematics & Number Theory (`MATH`)
- **Inclusion**: Prime distribution functions, modular integer congruences, abstract group theory, Diophantine equations, and algebraic geometry.
- **Exclusion**: Exclude financial option pricing equations or commercial software encryption tools (route to QFIN, SEC).
- **Queries**:
  1. Riemann zeta function analytical continuation non-trivial zeros critical strip hypothesis
  2. Fermat Last Theorem modularity theorem elliptic curves semi-stable Frey curves Wiles
  3. prime number theorem asymptotic distribution of primes logarithmic integral Li(x)
  4. abstract group theory Sylow theorems p-groups finite simple groups classification
  5. algebraic number fields ring of integers Dedekind domains unique ideal factorization
  6. modular forms Ramanujan tau function Hecke operators Fourier coefficients
  7. Diophantine equations integer solutions Birch and Swinnerton-Dyer conjecture ranks
  8. quadratic reciprocity Gauss lemma Legendre Jacobi symbols computational proofs
  9. Galois theory solvability of polynomial equations by radicals quintic insolvability
  10. p-adic numbers valuation metric completions Hensel lemma roots in Qp

#### Sector 137: Mathematical Analysis & Differential Equations (`ANAL`)
- **Inclusion**: Lebesgue integration, boundary-value partial differential equations (PDEs), Hilbert/Banach functional spaces, and complex variable functions.
- **Exclusion**: Exclude applied engineering fluid simulations or discrete graph algorithms (route to FLUD, DISC).
- **Queries**:
  1. Lebesgue integration dominated convergence theorem vs monotone convergence theorem
  2. Cauchy-Riemann equations holomorphic functions residue theorem contour integration
  3. partial differential equations Navier-Stokes existence and smoothness Millennium problem
  4. Sobolev spaces weak solutions to elliptic boundary value partial differential equations
  5. Banach fixed point theorem contraction mapping principle Picard-Lindelof existence
  6. Fourier transform in L2 space Plancherel theorem Fourier inversion theorem Schwartz space
  7. Hilbert space spectral theorem compact self-adjoint operators eigenvalue decomposition
  8. Sturm-Liouville boundary value problems orthogonal eigenfunctions generalized Fourier series
  9. calculus of variations Euler-Lagrange equations stationary action principle Hamilton
  10. ordinary differential equations stability Lyapunov function asymptotic stability criteria

#### Sector 138: Topology & Differential Geometry (`TOPO`)
- **Inclusion**: Topological homeomorphisms, fundamental homotopy groups, Riemannian manifold curvature tensors, and differential topological invariants.
- **Exclusion**: Exclude architectural building spatial layouts or land surveying maps (route to ARCH, CIVL).
- **Queries**:
  1. fundamental group first homotopy group pi-1 covering spaces van Kampen theorem
  2. Riemannian geometry Christoffel symbols curvature tensor geodesics Levi-Civita connection
  3. singular homology groups chain complexes exact sequences Mayer-Vietoris sequence
  4. Poincaré conjecture Perelman Ricci flow with surgery topology 3-manifolds
  5. differential forms de Rham cohomology Stokes theorem on smooth manifolds
  6. topological spaces compactness Heine-Borel theorem Tychonoff product theorem
  7. diffeomorphic classification of smooth 4-manifolds exotic R4 Donaldson invariants
  8. fiber bundles Hopf fibration principal bundles characteristic classes Chern classes
  9. Morse theory critical points index gradient flow handlebody decomposition manifolds
  10. knot theory Jones polynomial Alexander polynomial Reidemeister moves topological invariants

#### Sector 139: Probability & Mathematical Statistics (`STAT`)
- **Inclusion**: Mathematical probability theory, stochastic processes, Bayesian statistical inference, Central Limit Theorem derivations, and formal hypothesis testing methodologies.
- **Exclusion**: Exclude enterprise data warehouse dimensional modeling, business intelligence KPI dashboards, and corporate ETL pipelines (route to BINT).
- **Queries**:
  1. central limit theorem Lindeberg-Feller conditions characteristic function proof
  2. Bayesian parameter estimation conjugate priors posterior distribution Markov chain Monte Carlo
  3. Cramer-Rao lower bound Fisher information matrix minimum variance unbiased estimator
  4. martingales stopping times Doob optional stopping theorem martingale convergence
  5. non-parametric statistical hypothesis testing Wilcoxon signed-rank vs Mann-Whitney U test
  6. generalized linear models GLM exponential dispersion family canonical link functions
  7. stochastic differential equations Ito lemma stochastic calculus Black-Scholes SDE
  8. Neyman-Pearson lemma uniformly most powerful test likelihood ratio test statistic
  9. asymptotic normality of maximum likelihood estimators consistency efficiency properties
  10. bootstrap resampling confidence intervals bias-corrected accelerated BCa bootstrap

#### Sector 140: Discrete Mathematics & Combinatorics (`DISC`)
- **Inclusion**: Graph coloring theorems, Eulerian and Hamiltonian path problems, combinatorial enumeration, and Boolean satisfiability (SAT).
- **Exclusion**: Exclude applied web database indexing or network router cables (route to DBMS, NETW).
- **Queries**:
  1. graph theory four color theorem planar graphs chromatic number Kempe chains
  2. Ramsey theory Ramsey numbers R(s,t) bounds probabilistic method Erdos
  3. Hamiltonian path NP-completeness reduction from 3-SAT problem proof
  4. Eulerian circuit existence condition vertex degrees Konigsberg bridge problem
  5. generating functions Catalan numbers closed-form derivation recurrence relations
  6. Pólya enumeration theorem cycle index permutation groups symmetry counting
  7. Boolean satisfiability DPLL algorithm clause learning CDCL modern SAT solvers
  8. network flow Ford-Fulkerson algorithm max-flow min-cut theorem residual graph
  9. combinatorial design theory Steiner triple systems block designs projective planes
  10. matroid theory greedy algorithm optimality matroid intersection theorem

#### Sector 141: Planetary Science & Solar System Exploration (`PLAN`)
- **Inclusion**: Lunar and Martian surface regolith mineralogy, planetary atmospheric spectral transit analysis, impact crater physics, and planetary magnetic cores.
- **Exclusion**: Exclude deep-space cosmological black holes or aerospace rocket engineering (route to ASTRO, AERO).
- **Queries**:
  1. lunar regolith compositional analysis Apollo anorthosite crustal magma ocean hypothesis
  2. Martian atmospheric loss solar wind sputtering MAVEN spacecraft measurements
  3. gas giant planet interior structure hydrogen-helium phase diagram metallic hydrogen
  4. trans-Neptunian objects Kuiper belt orbital resonance Neptune Nice model migration
  5. impact crater scaling laws projectile kinetic energy transient crater excavation
  6. Europa subsurface ocean liquid water tidal dissipation interior heating ice shell thickness
  7. Titan atmosphere methane hydrological cycle organic tholins Cassini-Huygens data
  8. exoplanet transit spectroscopy atmospheric transmission spectra JWST transmission spectroscopy
  9. asteroid carbonaceous chondrite amino acid pre-biotic chemical composition Hayabusa2
  10. planetary magnetosphere reconnection solar wind dynamic pressure bow shock stand-off

#### Sector 142: Plasma Physics & Controlled Nuclear Fusion (`PLAS`)
- **Inclusion**: Tokamak and stellarator magnetic confinement, magnetohydrodynamic (MHD) plasma instabilities, Lawson criterion conditions, and RF plasma heating.
- **Exclusion**: Exclude commercial nuclear fission fuel rods or industrial semiconductor plasma etching (route to NUCL, SEMI).
- **Queries**:
  1. tokamak magnetic confinement plasma safety factor q-profile neoclassical tearing modes
  2. Lawson criterion triple product density temperature confinement time for D-T fusion
  3. stellarator magnetic field design modular non-planar coils quasi-isodynamic optimization
  4. magnetohydrodynamics MHD equilibrium Grad-Shafranov equation solution plasma boundary
  5. inertial confinement fusion ICF indirect drive hohlraum cryogenic target implosion symmetry
  6. plasma wave dispersion relation electron plasma Langmuir waves ion acoustic waves
  7. radio-frequency plasma heating ion cyclotron resonance heating ICRH antenna coupling
  8. plasma edge localized modes ELMs resonant magnetic perturbations RMP mitigation
  9. Debye shielding Debye length and plasma parameter collective behavior definition
  10. divertor heat flux detachment neon impurity seeding plasma-surface interactions

### Law, Governance & Public Policy

#### Sector 143: Constitutional & Administrative Law (`CLAW`)
- **Inclusion**: Constitutional judicial review, separation of legislative and executive powers, administrative court challenges, and federalism jurisprudence.
- **Exclusion**: Exclude internal government agency personnel administration, civil service merit staffing, and agency budget execution (route to PADM).
- **Queries**:
  1. Marbury v Madison doctrine of judicial review constitutional supremacy standard
  2. Administrative Procedure Act APA arbitrary and capricious standard judicial review
  3. Chevron deference vs Loper Bright judicial review of federal agency statutory interpretation
  4. commerce clause Article I Section 8 substantial effects test Wickard v Filburn
  5. substantive due process Fourteenth Amendment fundamental privacy rights strict scrutiny
  6. nondelegation doctrine intelligible principle test separation of powers challenges
  7. First Amendment commercial speech Central Hudson four-part intermediate scrutiny test
  8. presidential executive orders scope of Article II authority Youngstown steel seizure
  9. standing doctrine Article III injury in fact causation and redressability requirements
  10. equal protection clause Fourteenth Amendment suspect classification tiers of scrutiny

#### Sector 144: Corporate Law & Governance (`CORP`)
- **Inclusion**: Board of directors fiduciary duties, shareholder voting rights, merger legal documentation, and corporate securities disclosure mandates.
- **Exclusion**: Exclude criminal white-collar embezzlement prosecutions or corporate tax return calculations (route to CRIM, TAX).
- **Queries**:
  1. Delaware General Corporation Law DGCL business judgment rule rebutting presumption
  2. fiduciary duties of corporate directors duty of care vs duty of loyalty Revlon duties
  3. shareholder derivative lawsuit demand requirement vs demand futility Aronson test
  4. piercing the corporate veil alter ego doctrine undercapitalization commingling funds
  5. proxy access rules SEC Rule 14a-8 shareholder proposals exclusion ordinary business
  6. corporate merger appraisal rights fair value determination statutory dissenting shareholders
  7. special litigation committee SLC independence and good faith investigation standard
  8. dual-class share structures unequal voting rights sunset provisions institutional investor concerns
  9. insider trading SEC Rule 10b-5 classical theory vs misappropriation theory Dirks tipper-tippee
  10. limited liability company LLC operating agreement fiduciary duty waiver provisions Delaware

#### Sector 145: Intellectual Property & Patent Law (`IPLAW`)
- **Inclusion**: Patent novelty and non-obviousness litigation, trademark brand infringement, copyright fair use legal doctrines, and trade secret disputes.
- **Exclusion**: Exclude generic corporate trademark advertising campaigns or software coding (route to ADVT, WEBD).
- **Queries**:
  1. patent novelty 35 USC 102 prior art anticipation vs obviousness Graham factors 103
  2. Alice Corp two-step framework patent eligible subject matter abstract ideas software
  3. trademark infringement likelihood of confusion Polaroid factors circuit court standards
  4. copyright fair use four factor defense transformativeness Campbell v Acuff-Rose
  5. patent claim construction Markman hearing intrinsic vs extrinsic evidence canons
  6. Defend Trade Secrets Act DTSA trade secret misappropriation reasonable security measures
  7. doctrine of equivalents patent infringement insubstantial differences prosecution history estoppel
  8. trademark dilution Trademark Dilution Revision Act TDRA tarnishment vs blurring
  9. inter partes review IPR Patent Trial and Appeal Board PTAB prior art invalidity
  10. copyright digital millennium copyright act DMCA safe harbor notice and takedown section 512

#### Sector 146: Criminal Law & Procedure (`CRIM`)
- **Inclusion**: Mens rea criminal culpability standards, constitutional search and seizure warrants, grand jury indictment procedures, and sentencing guidelines.
- **Exclusion**: Exclude civil tort property damage lawsuits or commercial contract disputes (route to CLAW, CORP).
- **Queries**:
  1. Fourth Amendment exclusionary rule Terry stop reasonable suspicion vs probable cause
  2. mens rea criminal culpability levels Model Penal Code purpose knowledge recklessness negligence
  3. Miranda warnings Fifth Amendment custodial interrogation waiver voluntariness test
  4. Brady v Maryland prosecutorial obligation to disclose material exculpatory evidence
  5. ineffective assistance of counsel Sixth Amendment Strickland v Washington two-prong test
  6. double jeopardy clause Fifth Amendment blockburger same elements test separate sovereigns
  7. insanity defense legal standards M'Naghten rule vs irresistible impulse Model Penal Code
  8. grand jury indictment process federal rules of criminal procedure rule 6 secrecy
  9. hearsay rule exceptions excited utterance present sense impression confrontation clause Crawford
  10. Eighth Amendment cruel and unusual punishment sentencing proportionality guidelines

#### Sector 147: International Law & Sovereign Treaties (`INTL`)
- **Inclusion**: Public international law, International Court of Justice (ICJ) jurisdiction, treaty legal enforcement, state sovereign immunity, and international arbitration.
- **Exclusion**: Exclude diplomatic protocol negotiations, ambassadorial press relations, and geopolitical diplomatic strategy (route to DIPL).
- **Queries**:
  1. Vienna Convention on the Law of Treaties VCLT treaty interpretation pacta sunt servanda
  2. customary international law opinio juris and general state practice requirements
  3. state sovereign immunity Foreign Sovereign Immunities Act FSIA commercial activity exception
  4. International Court of Justice ICJ contentious jurisdiction optional clause declaration
  5. international bilateral investment treaties BITs investor-state dispute settlement ISDS
  6. jus cogens peremptory norms non-derogable international law torture prohibition
  7. extradition treaties dual criminality principle political offense exception
  8. United Nations Security Council Chapter VII binding enforcement resolutions sanction powers
  9. Geneva Conventions international humanitarian law combatant status civilian protection
  10. maritime delimitation international court baseline equitable principles equidistance line

#### Sector 148: Cyber Law & Data Privacy Compliance (`CYBL`)
- **Inclusion**: GDPR and CCPA regulatory compliance, cross-border personal data transfer legal frameworks, data breach notification laws, and digital privacy.
- **Exclusion**: Exclude technical firewall packet filtering or cryptographic cipher coding (route to SEC).
- **Queries**:
  1. General Data Protection Regulation GDPR legal basis for processing consent vs legitimate interests
  2. California Consumer Privacy Act CCPA consumer rights to delete opt out of sale dark patterns
  3. EU-US Data Privacy Framework cross-border data transfer adequacy standard contractual clauses
  4. data breach notification statutory timelines 72-hour GDPR reporting requirements
  5. Computer Fraud and Abuse Act CFAA exceeding authorized access Van Buren Supreme Court ruling
  6. biometric data privacy acts BIPA Illinois statutory damages written consent requirements
  7. right to be forgotten erasure under GDPR Article 17 public interest balancing test
  8. children online privacy protection act COPPA verifiable parental consent requirements
  9. data protection officer DPO independence conflict of interest duties GDPR Article 38
  10. electronic communications privacy act ECPA stored communications act SCA warrant requirements

#### Sector 149: Labor & Employment Law (`LABR`)
- **Inclusion**: National labor relations collective bargaining, FLSA wage and overtime legal mandates, workplace discrimination legal claims, and employee non-competes.
- **Exclusion**: Exclude internal HR recruiting interviews or corporate training curriculum (route to HRTA, TRNG).
- **Queries**:
  1. National Labor Relations Act NLRA section 7 protected concerted activity social media
  2. Fair Labor Standards Act FLSA exempt vs non-exempt salary threshold duties test
  3. Title VII Civil Rights Act disparate treatment McDonnell Douglas burden shifting framework
  4. independent contractor vs employee economic realities test Department of Labor rules
  5. Americans with Disabilities Act ADA reasonable accommodation interactive process undue hardship
  6. mandatory employee arbitration agreements class action waivers Epic Systems precedent
  7. whistleblower retaliation protection Sarbanes-Oxley SOX OSHA complaint procedures
  8. family and medical leave act FMLA serious health condition employer notice requirements
  9. non-compete covenant enforceability geographic scope duration legitimate business interests
  10. union organizing collective bargaining impasse mandatory subjects of bargaining Taft-Hartley

#### Sector 150: Environmental & Land Use Law (`ENVL`)
- **Inclusion**: Environmental Impact Statements (NEPA), Clean Air/Water Act regulatory permits, CERCLA Superfund liability, and wetland conservation laws.
- **Exclusion**: Exclude technical soil pollution cleanup equipment or industrial smokestack scrubber designs (route to REMD, AIRQ).
- **Queries**:
  1. National Environmental Policy Act NEPA environmental impact statement EIS adequacy review
  2. Clean Water Act section 404 wetlands jurisdiction waters of the United States WOTUS Sackett
  3. CERCLA Superfund strict joint and several liability potentially responsible parties PRPs
  4. Clean Air Act national ambient air quality standards NAAQS cooperative federalism SIPs
  5. Endangered Species Act ESA section 7 biological opinion jeopardy finding critical habitat
  6. municipal zoning regulatory taking Lucas total taking vs Penn Central balancing test
  7. Resource Conservation and Recovery Act RCRA hazardous waste cradle-to-grave tracking
  8. environmental citizen suit provisions standing requirement Sierra Club v Morton
  9. coastal zone management act consistency review state federal agency determinations
  10. toxic substances control act TSCA chemical risk evaluation substantial hazard reporting

#### Sector 151: Immigration & Nationality Law (`IMMG`)
- **Inclusion**: Employment-based visa petitions, political asylum credible fear determinations, deportation defense proceedings, and citizenship naturalization statutes.
- **Exclusion**: Exclude international war refugee humanitarian treaties or domestic civil employment contracts (route to HMRT, LABR).
- **Queries**:
  1. H-1B specialty occupation visa petition prevailing wage labor condition application LCA
  2. employment-based permanent residency PERM labor certification recruitment audit rules
  3. EB-1 extraordinary ability visa petition criteria totality of circumstances Kazarian test
  4. political asylum credible fear interview standards well-founded fear persecution grounds
  5. cancellation of removal for non-permanent residents exceptional and extremely unusual hardship
  6. unlawful presence 3-year and 10-year inadmissibility bars waiver Form I-601A
  7. naturalization continuous residence vs physical presence statutory requirements N-400
  8. adjustment of status Form I-485 Section 245i eligibility public charge rule assessment
  9. deportation immigration court removal proceedings notice to appear NTA Pereira rule
  10. consular nonimmigrant visa processing 214b immigrant intent presumption rebutting evidence

#### Sector 152: Antitrust & Competition Law (`ANTI`)
- **Inclusion**: Sherman Act monopoly abuse enforcement, horizontal price-fixing cartel investigations, Hart-Scott-Rodino pre-merger reviews, and market concentration.
- **Exclusion**: Exclude standard routine contract signing or general corporate marketing strategy (route to CORP, ADVT).
- **Queries**:
  1. Sherman Act Section 1 per se horizontal price-fixing collusion vs rule of reason analysis
  2. Sherman Act Section 2 monopolization monopoly power exclusionary predatory conduct
  3. Hart-Scott-Rodino HSR antitrust pre-merger notification thresholds second request review
  4. relevant antitrust market definition hypothetical monopolist test SSNIP methodology
  5. Clayton Act Section 7 horizontal merger guidelines Herfindahl-Hirschman Index HHI change
  6. refusal to deal essential facilities doctrine Aspen Skiing Trinko Supreme Court rulings
  7. tying arrangements anti-competitive market foreclosure separate product test
  8. vertical non-price restraints territorial resale restrictions Leegin rule of reason
  9. exclusive dealing contracts Clayton Act Section 3 foreclosure percentage analysis
  10. antitrust leniency program Department of Justice amnesty for corporate whistleblowers

#### Sector 153: Public Administration & Civil Governance (`PADM`)
- **Inclusion**: Civil service merit staffing systems, public agency operational budgeting, government administrative performance auditing, and bureaucratic operations.
- **Exclusion**: Exclude constitutional judicial review litigation, court statutory interpretation, or private corporate management (route to CLAW, ORGB).
- **Queries**:
  1. civil service merit staffing Pendleton Act competitive examination federal civil service
  2. public sector program budgeting planning-programming-budgeting system PPBS performance metrics
  3. government performance and results act GPRA strategic goals performance indicator tracking
  4. bureaucratic street-level bureaucracy administrative discretion Michael Lipsky theory
  5. public administrative rulemaking notice and comment docket Federal Register publication
  6. intergovernmental grant administration categorical grants vs block grants
  7. municipal civil service merit classification salary grade standardization and ombudsman review
  8. Freedom of Information Act FOIA federal agency response timeline exemption fee waivers
  9. public sector capital asset budgeting depreciation replacement fund reserve scheduling
  10. ombudsman offices citizen administrative grievance mediation public accountability metrics

#### Sector 154: Diplomacy & International Relations (`DIPL`)
- **Inclusion**: Ambassadorial bilateral negotiations, diplomatic statecraft, geopolitical alliance summit diplomacy, and foreign ministry state relations.
- **Exclusion**: Exclude formal international court lawsuits, treaty legal liability arbitration, and international law statutes (route to INTL).
- **Queries**:
  1. Vienna Convention on Diplomatic Relations persona non grata diplomatic immunity inviolability
  2. bilateral embassy negotiations summit diplomacy backchannel track II diplomacy
  3. geopolitical balance of power alliance deterrence NATO Article 5 mutual defense
  4. diplomatic recognition of foreign governments de jure vs de facto foreign policy
  5. bilateral consular conventions Vienna Convention consular notification upon arrest
  6. foreign ministry diplomatic cable protocol classified reporting structure state department
  7. multilateral treaty negotiation conference diplomacy drafting final act consensus rules
  8. coercive economic diplomacy targeted sanctions smart sanctions secondary boycott impacts
  9. diplomatic asylum embassy premises international law Latin American asylum conventions
  10. peacebuilding post-conflict reconciliation UN mediation special envoy mandates

#### Sector 155: Defense Strategy & National Security (`DEFP`)
- **Inclusion**: National military deterrence doctrine, strategic nuclear arms treaties, defense equipment procurement strategy, and intelligence threat assessments.
- **Exclusion**: Exclude local municipal firefighter emergency response or civil airport control (route to EMRG, AVIA).
- **Queries**:
  1. nuclear deterrence strategy mutually assured destruction MAD second-strike capability
  2. national military strategy multi-domain operations air land sea space cyber integration
  3. defense major acquisition program DoD 5000 series milestone A B C decision gates
  4. foreign military sales FMS vs direct commercial sales defense security cooperation
  5. joint chiefs of staff unified combatant commands geographic vs functional commands
  6. electronic warfare EW radar jamming signals intelligence SIGINT electronic counter-countermeasures
  7. unmanned aerial vehicle swarm tactical doctrine defensive anti-drone air defense
  8. classified defense information security clearance adjudication SF-86 continuous evaluation
  9. missile defense kinetic interceptor exo-atmospheric kill vehicle phase of flight engagement
  10. military logistics operational contract support defense supply chain vulnerability audit

#### Sector 156: Urban Planning & Municipal Policy (`URBN`)
- **Inclusion**: Municipal master land-use zoning, transit-oriented development density, public sidewalk easements, and municipal building codes.
- **Exclusion**: Exclude structural concrete bridge design or individual building architectural blueprint drawings (route to CIVL, ARCH).
- **Queries**:
  1. Euclidean zoning vs form-based codes transit-oriented development TOD density bonuses
  2. complete streets urban design bicycle pedestrian lane integration traffic calming
  3. inclusionary zoning affordable housing mandatory set-aside percentage developer incentives
  4. municipal master comprehensive plan 20-year land use capital improvement programming
  5. transfer of development rights TDR sending and receiving areas historic preservation
  6. urban heat island mitigation cool roofs reflective pavements urban tree canopy target
  7. spatial GIS suitability analysis multi-criteria overlay for municipal public transit expansion
  8. traffic impact analysis TIA developer trip generation highway access management
  9. public private partnerships P3 municipal urban redevelopment tax increment financing TIF
  10. brownfield urban infill mixed-use revitalization environmental cleanup zoning grants

#### Sector 157: Emergency Management & Homeland Security (`EMRG`)
- **Inclusion**: Disaster Incident Command Systems (ICS), regional hurricane evacuation route planning, disaster relief grant coordination, and hazard mitigation.
- **Exclusion**: Exclude hospital ICU emergency resuscitation or general weather forecasting (route to ANES, CLIM).
- **Queries**:
  1. incident command system ICS unified command structure emergency operations center EOC
  2. national incident management system NIMS resource typing mutual aid compacts EMAC
  3. community hazard vulnerability assessment HVA all-hazards mitigation plan FEMA approval
  4. emergency public mass notification system WEA cell broadcast reverse 911 protocols
  5. disaster declaration process Stafford Act emergency vs major disaster presidential declaration
  6. continuity of operations planning COOP alternate facility devolution federal standards
  7. evacuation traffic contraflow lane reversal modeling regional hurricane evacuation
  8. post-disaster debris management plan volume estimation FEMA public assistance category A
  9. emergency medical services surge capacity mass casualty incident triage START method
  10. tabletop disaster exercise design HSEEP homeland security exercise evaluation program

#### Sector 158: Public Procurement & Government Contracting (`PROC`)
- **Inclusion**: Government public-sector procurement, Federal Acquisition Regulation (FAR) compliance, competitive sealed RFP bidding, and public vendor bid protests.
- **Exclusion**: Exclude private enterprise commercial supplier purchasing and commercial supply chain inventory logistics (route to SCM).
- **Queries**:
  1. Federal Acquisition Regulation FAR Part 15 contracting by negotiation competitive proposals
  2. best value tradeoff source selection lowest price technically acceptable LPTA criteria
  3. Government Accountability Office GAO bid protest timeliness rules and CICA stay
  4. small business set-aside procurement 8a HUBZone woman-owned small business WOSB
  5. cost-plus-fixed-fee CPFF vs firm-fixed-price FFP government contract risk allocation
  6. Buy American Act BAA compliance domestic manufacturing content threshold certification
  7. contractor past performance evaluation CPARS database contractor past performance ratings
  8. Defense Federal Acquisition Regulation Supplement DFARS cybersecurity clause 252.204-7012
  9. government contract termination for convenience T4C settlement allowable cost recovery
  10. General Services Administration GSA multiple award schedule MAS commercial item pricing

#### Sector 159: Human Rights Law & Humanitarian Policy (`HMRT`)
- **Inclusion**: Geneva Conventions wartime protections, international war crimes prosecutions, universal human rights conventions, and political prisoner advocacy.
- **Exclusion**: Exclude domestic workplace minimum wage overtime legal disputes (route to LABR).
- **Queries**:
  1. Universal Declaration of Human Rights UDHR international covenant on civil and political rights ICCPR
  2. International Criminal Court ICC Rome Statute war crimes genocide crimes against humanity
  3. refugee status 1951 Geneva Refugee Convention principle of non-refoulement standard
  4. European Court of Human Rights ECHR Article 3 prohibition of inhuman degrading treatment
  5. human rights due diligence corporate responsibility UN Guiding Principles on Business Ruggie
  6. Convention Against Torture CAT universal jurisdiction state reporting committee reviews
  7. indigenous peoples rights UN declaration FPIC free prior and informed consent
  8. amnesty international human rights report verification documentation of unlawful detention
  9. humanitarian access international humanitarian law non-governmental organization NGO protection
  10. transitional justice truth commissions reparations restorative justice after civil conflict

#### Sector 160: Maritime Law & Admiralty Jurisdiction (`ADMR`)
- **Inclusion**: Vessel salvage rights and liens, maritime collision liability apportionment, Jones Act seafarer injury claims, and carriage of goods by sea statutes.
- **Exclusion**: Exclude physical shipyard naval hull architecture or commercial container dispatch (route to MARN, FRGT).
- **Queries**:
  1. admiralty jurisdiction federal court nexus test maritime tort locality and maritime nexus
  2. Jones Act seaman injury claims unseaworthiness doctrine maintenance and cure benefits
  3. Carriage of Goods by Sea Act COGSA carrier liability five hundred dollar package limitation
  4. general average sacrifice York-Antwerp Rules contribution expenditure adjustment
  5. maritime salvage law pure salvage voluntary service success reward Lloyd open form LOF
  6. vessel limitation of liability act of 1851 limitation fund vessel value and freight
  7. maritime liens maritime lien priorities necessaries supply vessel arrest Rule C arrest
  8. ship collision liability proportionate fault Brussels Collision Convention navigation rules COLREGS
  9. charter party agreements time charter vs voyage charter laytime demurrage dispatch terms
  10. marine insurance hull and machinery policy perils of the sea warranty of seaworthiness

#### Sector 161: Aviation Law & Airspace Regulation (`AVIA`)
- **Inclusion**: Federal Aviation Administration (FAA) flight safety regulations, international ICAO airspace transit rights, aircraft registration liens, and accident legal inquiries.
- **Exclusion**: Exclude aerodynamic airplane wing design or commercial air freight shipping (route to AERO, FRGT).
- **Queries**:
  1. Chicago Convention of 1944 five freedoms of the air bilateral air service agreements
  2. Federal Aviation Administration FAA Part 121 air carrier certification operating rules
  3. Warsaw Convention vs Montreal Convention carrier liability passenger injury baggage delay
  4. National Transportation Safety Board NTSB aircraft accident investigation party system
  5. FAA Part 107 commercial small unmanned aircraft systems drone flight over people waivers
  6. airport noise and capacity act ANCA stage 3 stage 4 noise certification flight curfew
  7. aircraft registration Cape Town Treaty international registry mobile equipment aircraft liens
  8. aviation pilot certification medical certificate Part 67 disqualifying medical conditions
  9. air traffic control separation minima radar vs procedural separation flight levels
  10. airline antitrust immunity international alliance joint venture airport slot allocation rules

#### Sector 162: Space Law & Orbital Policy (`SPAC`)
- **Inclusion**: Outer Space Treaty liability conventions, satellite orbital geostationary slot allocations (ITU), orbital debris mitigation legal guidelines, and lunar resource accords.
- **Exclusion**: Exclude astronomy telescope astrophysics or rocket motor combustion (route to ASTRO, AERO).
- **Queries**:
  1. Outer Space Treaty of 1967 non-appropriation principle national sovereignty space exploration
  2. Space Liability Convention absolute liability for damage caused by space objects on Earth
  3. Registration Convention registration of objects launched into outer space orbital parameters
  4. Artemis Accords bilateral principles for civilian space exploration lunar safety zones
  5. International Telecommunication Union ITU geostationary orbital slot frequency coordination
  6. orbital debris mitigation guidelines 25-year deorbit rule space traffic management
  7. commercial space launch licensing FAA Office of Commercial Space Transportation AST Part 450
  8. Moon Agreement planetary protection lunar mining commercial resource extraction rights
  9. outer space militarization legal constraints weaponization of space kinetic ASAT testing
  10. inter-agency space debris coordination committee IADC orbital collision avoidance maneuvers

### Media, Arts, Humanities & Design

#### Sector 163: Journalism & News Media (`JOUR`)
- **Inclusion**: Investigative news reporting, editorial source attribution ethics, Freedom of Information Act (FOIA) public records requests, and newsroom fact-checking.
- **Exclusion**: Exclude corporate public relations press releases or creative fictional literature (route to PRCM, PUBL).
- **Queries**:
  1. investigative journalism techniques verifying anonymous whistleblowers documents
  2. Freedom of Information Act FOIA request drafting and federal agency appeals
  3. Society of Professional Journalists SPJ code of ethics conflict of interest rules
  4. data journalism analyzing municipal expenditure public datasets with Python R
  5. shield laws journalist privilege protecting confidential source identities in court
  6. newsroom fact-checking workflows verifying viral social media claims verification
  7. narrative longform investigative journalism structuring multi-part investigative series
  8. attribution standards background deep background off-the-record guidelines
  9. libel and defamation actual malice standard New York Times v Sullivan public figures
  10. digital newsroom metrics unique visitors engagement time vs clickbait analytics

#### Sector 164: Cinematography & Film Production (`FILM`)
- **Inclusion**: Live-action physical cinematography, camera optics and lenses, on-set physical actor lighting, live-action film editing, and color grading (including live footage integrating visual effects).
- **Exclusion**: Exclude primary 3D digital character animation, skeletal rigging, keyframe motion curves, and standalone CGI procedural visual effects (route to ANIM).
- **Queries**:
  1. three-point lighting setup key fill backlight lighting ratios for dramatic scenes
  2. anamorphic vs spherical cinema lenses bokeh optical flare character depth of field
  3. ACES color management workflow Academy Color Encoding System digital intermediate
  4. non-linear video editing narrative pacing continuity editing and match cuts
  5. camera sensor dynamic range log color profiles Arri LogC vs Sony S-Log3
  6. shutter angle 180-degree rule motion blur cinematic shutter speed correlation
  7. film sound design Foley recording ADR automated dialogue replacement synchronization
  8. blocking and camera movement dolly track vs Steadicam vs motorized gimbal
  9. production scheduling call sheets stripboard scheduling movie budget breakdowns
  10. color grading look up tables LUTs primary and secondary color wheel grading DaVinci

#### Sector 165: Audio Production & Sound Engineering (`MUSP`)
- **Inclusion**: Digital Audio Workstation (DAW) multitrack recording, parametric EQ mastering, dynamic compression, and studio microphone polar patterns.
- **Exclusion**: Exclude architectural room acoustic dampening engineering or video camera operation (route to ACOU, FILM).
- **Queries**:
  1. parametric equalizer dynamic EQ sidechain compression vocal frequency pocketing
  2. studio monitor speaker placement room mode acoustic standing waves calibration
  3. microphone polar patterns cardioid omnidirectional figure-8 proximity effect
  4. audio mastering loudness standards LUFS integrated loudness streaming platforms
  5. multitrack drum kit recording phase alignment snare and overhead stereo microphone
  6. audio summing analog summing mixers vs 64-bit floating point DAW in-the-box
  7. transient shaper attack and sustain manipulation drum punch dynamic control
  8. convolution reverb impulse response IR acoustic space modeling in music mixing
  9. dither algorithms noise shaping 24-bit to 16-bit audio export quantization distortion
  10. MIDI MPE MIDI polyphonic expression multidimensional synth parameter modulation

#### Sector 166: Graphic Design & Visual Typography (`GRPH`)
- **Inclusion**: Vector branding illustration, typographic kerning and hierarchy, CMYK print pre-press separation, and corporate visual style guides.
- **Exclusion**: Exclude interactive digital web wireframes or oil fine art painting (route to UXUI, FINE).
- **Queries**:
  1. typographic hierarchy kerning tracking leading font pairing sans-serif with serif
  2. grid systems in graphic design Swiss style international typographic style layout
  3. vector bezier curve mathematical handles curvature continuity G0 G1 G2
  4. color theory CMYK subtractive print vs RGB additive digital spot Pantone PMS
  5. branding visual identity guidelines logo mark spacing clear space color palette
  6. print pre-press bleed crop marks rich black ink density trapping specifications
  7. poster design negative space Gestalt principles figure-ground relationship visual balance
  8. editorial magazine layout modular grid design baseline grid alignment InDesign
  9. icon design pixel grid alignment SVG stroke geometry scalability guidelines
  10. packaging design dieline vector layout fold lines embossing foil stamping print

#### Sector 167: Animation & CGI Visual Effects (`ANIM`)
- **Inclusion**: 3D computer animation, digital character skeletal rigging, keyframe motion easing curves, particle fluid dynamics simulations, and CGI visual effects (including CGI assets created for live-action integration).
- **Exclusion**: Exclude live-action physical camera cinematography, on-set actor lighting, and live-film editorial workflows (route to FILM, GAME).
- **Queries**:
  1. 12 principles of animation squash and stretch anticipation timing staging Disney
  2. 3D character rigging inverse kinematics forward kinematics blendshapes skinning weights
  3. particle fluid simulation smoothed particle hydrodynamics SPH splash foam Houdini
  4. ray tracing path tracing Monte Carlo global illumination sample noise reduction
  5. keyframe graph editor Bezier animation curves tangent manipulation ease in out
  6. rigid body dynamics destruction simulation voronoi fracture constraint networks
  7. digital compositing green screen chroma keying despill edge blending Nuke
  8. subsurface scattering SSS skin rendering Henyey-Greenstein phase function
  9. character hair and fur grooming procedural guide curve dynamics velocity collision
  10. motion capture mocap optical marker cleanup retargeting to 3D character skeletons

#### Sector 168: Architectural Design & History (`ARCH`)
- **Inclusion**: Building spatial floor plans, daylighting orientation studies, Building Information Modeling (BIM) aesthetics, and historical architectural orders.
- **Exclusion**: Exclude structural concrete steel load calculations or municipal zoning permits (route to CIVL, URBN).
- **Queries**:
  1. schematic spatial programming architectural bubble diagrams circulation corridor design
  2. passive solar building design orientation thermal mass overhang shading calculation
  3. building information modeling BIM Revit level of development LOD 300 vs 400
  4. classical architectural orders Doric Ionic Corinthian column proportion entablature
  5. Modernist architecture Le Corbusier Five Points of Architecture pilotis ribbon windows
  6. building daylighting daylight factor DF spatial daylight autonomy sDA calculations
  7. biophilic architectural design incorporating living walls natural ventilation patterns
  8. facade fenestration curtain wall glass thermal performance solar heat gain SHGC
  9. adaptive reuse converting industrial warehouse heritage structures residential lofts
  10. architectural acoustics concert hall geometry shoe-box vs vineyard seating layout

#### Sector 169: Industrial & Physical Product Design (`INDD`)
- **Inclusion**: Consumer product physical form factors, ergonomic hand-grip design, rapid physical prototyping, and manufacturing casing aesthetics.
- **Exclusion**: Exclude software smartphone UI buttons or factory conveyor robotics (route to UXUI, ROB).
- **Queries**:
  1. design for manufacturing DFM plastic injection molding draft angles and wall thickness
  2. human factors engineering anthropometric percentile measurements hand-grip ergonomics
  3. rapid prototyping CNC machining vs polyurethane vacuum casting functional testing
  4. consumer product physical form language split lines parting line cosmetic design
  5. material selection Ashby chart Young modulus vs density product enclosure
  6. design thinking methodology double diamond discover define develop deliver stages
  7. snap-fit cantilever joints plastic beam deflection calculation strain limits
  8. physical product rendering photorealistic Keyshot material texturing and lighting
  9. tactile button feel click ratio actuation force membrane switch tactile dome
  10. sustainable circular product design modular disassembly lifecycle repairability

#### Sector 170: User Experience & Interface Design (`UXUI`)
- **Inclusion**: User persona journey maps, clickable Figma wireframes, usability heuristic evaluations, and interactive design system UI tokens.
- **Exclusion**: Exclude backend CSS/HTML browser code writing or physical plastic casing styling (route to WEBD, INDD).
- **Queries**:
  1. Nielsen Norman usability heuristics 10 principles evaluation user interface audit
  2. user persona creation empirical user interview data journey mapping touchpoints
  3. Figma design system auto-layout components variants and responsive UI tokens
  4. information architecture card sorting open vs closed navigation tree testing
  5. accessible user interface color contrast ratio WCAG 2.1 AA minimum 4.5 to 1
  6. micro-interactions UI animation timing curves feedback state transitions
  7. usability testing protocol think-aloud method task completion rate and SUS score
  8. form design best practices inline validation error states clear CTA hierarchy
  9. mobile touch target sizes Apple Human Interface Guidelines 44x44 pt minimum
  10. A/B testing user interface button placement conversion rate statistical significance

#### Sector 171: Fashion Design & Garment Construction (`FASH`)
- **Inclusion**: Apparel pattern drafting, textile fabric drape, garment runway styling, and mass-market garment assembly specifications.
- **Exclusion**: Exclude medical skin treatments or industrial agricultural cotton harvesting (route to DERM, AGRN).
- **Queries**:
  1. garment pattern making flat pattern drafting dart manipulation bodice sloper
  2. textile fabric weave structures plain weave twill satin thread count drape
  3. haute couture draping on dress form bias cut fabric manipulation silk chiffon
  4. tech pack garment production specification sheet measurements bill of materials
  5. sustainable fashion organic cotton vs linen recycled polyester water lifecycle
  6. grading garment patterns size increments standardized sizing charts
  7. apparel garment stitching seam finishes French seams overlock serging flatlock
  8. color forecasting trend analysis WGSN seasonal mood board collection theme
  9. knitwear gauge fully fashioned knitwear jacquard vs intarsia knitting machine
  10. tailoring bespoke suit construction floating canvas horsehair chest piece lapel

#### Sector 172: Book Publishing & Literary Translation (`PUBL`)
- **Inclusion**: Book manuscript acquisition, copyediting style guides, international literary translation nuances, and print book distribution.
- **Exclusion**: Exclude investigative daily newspaper newsrooms or academic research library cataloging (route to JOUR, LIBR).
- **Queries**:
  1. book manuscript acquisitions editor editorial board book proposal valuation
  2. copyediting style guides Chicago Manual of Style 17th ed vs AP stylebook
  3. international subsidiary rights foreign language translation licensing Frankfurt Book Fair
  4. literary translation nuances equivalence cultural idiom localization register
  5. book production typography interior book design margins running heads InDesign
  6. print on demand POD vs offset book printing unit economics breakeven run
  7. ISBN international standard book number assignment Barcode EAN-13 generation
  8. author publishing contract royalty escalation clauses advance payout milestones
  9. proofreading printer blueline galley proofs errata correction typographical error
  10. ebook conversion EPUB3 formatting reflowable text vs fixed layout accessibility

#### Sector 173: Advertising & Media Buying Strategy (`ADVT`)
- **Inclusion**: Creative commercial advertising campaigns, target audience demographic buying, digital ad impression targeting, and brand marketing positioning.
- **Exclusion**: Exclude crisis PR press releases or antitrust anti-monopoly litigation (route to PRCM, ANTI).
- **Queries**:
  1. programmatic media buying demand side platform DSP real-time bidding RTB CPM
  2. advertising creative brief unique selling proposition USP consumer insight
  3. media planning reach and frequency gross rating points GRP target rating points
  4. brand positioning strategy perceptual mapping competitive brand differentiation
  5. measuring advertising attribution multi-touch attribution MTA vs marketing mix modeling MMM
  6. commercial scriptwriting 30-second television spot storyboard creative review
  7. out of home OOH digital billboard foot-traffic impressions dwell time metrics
  8. paid search advertising Google Ads search intent quality score ad rank auction
  9. influencer marketing sponsorship disclosure FTC guidelines engagement rate ROI
  10. ad creative emotional appeals humor fear nostalgia impact on brand recall

#### Sector 174: Public Relations & Communications (`PRCM`)
- **Inclusion**: Corporate crisis communication containment, executive media briefings, press release drafting and distribution, and brand reputation management.
- **Exclusion**: Exclude paid advertising ad slots or investigative newspaper reporting (route to ADVT, JOUR).
- **Queries**:
  1. corporate crisis communication holding statement media briefing response playbook
  2. press release writing inverted pyramid structure media contact boilerplate SEO
  3. media relations pitch email journalists embargoed news exclusive distribution
  4. executive media training interview techniques bridging pivoting difficult questions
  5. stakeholder reputation management corporate social responsibility CSR communications
  6. measuring PR performance media share of voice sentiment analysis vs AVE metrics
  7. internal employee communications all-hands meeting executive messaging alignment
  8. press conference staging logistics Q&A protocol live stream media check-in
  9. brand narrative storytelling corporate reputation repair post-scandal recovery
  10. issues management environmental scanning identifying emerging reputational threats

#### Sector 175: Game Design & Narrative Systems (`GMDN`)
- **Inclusion**: Core gameplay mechanics loops, branching narrative quest trees, player economy balancing, and level progression design.
- **Exclusion**: Exclude real-time GPU shader graphics coding or 3D character bone rigging (route to GAME, ANIM).
- **Queries**:
  1. core gameplay loop action feedback reward player engagement loop design
  2. branching narrative dialogue tree design choice and consequence state flags
  3. in-game player economy virtual currency sink and faucet balancing inflation
  4. level design pacing flow state environmental storytelling breadcrumbing gating
  5. player motivation taxonomy Bartle player types achiever explorer socializer killer
  6. game mechanics balancing damage curves weapon DPS health pool TTK optimization
  7. emergent gameplay systems interaction physics mechanics systemic game design
  8. tutorials onboarding design teaching mechanics without intrusive text popups
  9. video game worldbuilding lore bible character backstory faction dynamics
  10. multiplayer game matchmaking rating MMR Elo rating system skill balancing

#### Sector 176: Museum Studies & Curatorial Preservation (`MUSE`)
- **Inclusion**: Museum exhibit curatorial theme design, artifact provenance verification, archival artwork conservation, and gallery loan agreements.
- **Exclusion**: Exclude physical ground archaeological trench digging or commercial retail art sales (route to ARCHY, FINE).
- **Queries**:
  1. museum exhibit design curatorial didactic wall text object placement storytelling
  2. provenance research investigating art object ownership history wartime looting
  3. preventive conservation museum gallery relative humidity 50 percent temperature 21C
  4. museum collections management software accession numbering deaccessioning ethics
  5. artifact mounting archival display cradles acid-free barrier materials conservation
  6. exhibit lighting lux limits UV infrared filtration sensitive paper textiles
  7. museum education public programming interactive docent tour gallery guides
  8. loan agreement between museums indemnity transit insurance condition reports
  9. repatriation of cultural heritage NAGPRA consultation museum ethics protocols
  10. conservation documentation condition reporting surface photography rake lighting

#### Sector 177: Philosophy & Philosophical Ethics (`PHIL`)
- **Inclusion**: Epistemological theories of truth, normative utilitarian and deontological ethics, formal metaphysics, and philosophy of mind.
- **Exclusion**: Exclude statutory legal codes or psychiatric clinical therapies (route to CLAW, PSYC).
- **Queries**:
  1. epistemology Gettier problem justified true belief analysis of knowledge
  2. normative ethics utilitarian consequentialism vs Kantian deontological categorical imperative
  3. philosophy of mind mind-body problem physicalism dualism hard problem consciousness
  4. formal symbolic logic propositional calculus first-order predicate logic proofs
  5. virtue ethics Aristotelian eudaimonia doctrine of the golden mean moral character
  6. existentialism Sartre radical freedom bad faith Camus myth of Sisyphus absurd
  7. philosophy of science Karl Popper falsificationism Thomas Kuhn paradigm shifts
  8. metaphysics problem of personal identity Ship of Theseus psychological continuity
  9. meta-ethics moral realism vs anti-realism moral expressivism error theory Mackie
  10. political philosophy John Rawls veil of ignorance difference principle original position

#### Sector 178: History & Historiographical Analysis (`HIST`)
- **Inclusion**: Primary source archival synthesis, historiographical methodological debates, chronological periodization, and past societal transformations.
- **Exclusion**: Exclude fossil dinosaur paleontology or contemporary international diplomacy (route to PALEO, DIPL).
- **Queries**:
  1. primary source archival criticism external authenticity vs internal credibility
  2. historiography Annales school long term structural history Fernand Braudel
  3. microhistory Carlo Ginzburg The Cheese and the Worms Carlo Poni methodology
  4. oral history interviewing methodologies memory reliability corroborating evidence
  5. diplomatic history analysis of declassified foreign ministry secret state cables
  6. social history from below working class archival records census analysis
  7. chronological periodization debates late antiquity vs early middle ages transition
  8. quantitative cliometrics using economic statistical data in historical analysis
  9. post-colonial historiography Subaltern Studies Gayatri Spivak archival bias
  10. material culture history reconstructing everyday life from archaeological artifacts

#### Sector 179: Linguistics & Phonetic Sciences (`LING`)
- **Inclusion**: Theoretical human linguistics, phonetics and phonology, grammatical generative syntax trees, morphology, sociolinguistics, and historical language evolution.
- **Exclusion**: Exclude machine learning transformer models, automated text tokenizers, and computational NLP algorithms (route to NLP).
- **Queries**:
  1. Chomsky generative syntax universal grammar X-bar theory tree structure c-command
  2. acoustic phonetics vowel formant frequencies F1 and F2 sound spectrograph analysis
  3. phonology distinctive features phonological assimilation rules underlying representation
  4. morphology morpheme identification inflectional vs derivational affixes agglutination
  5. sociolinguistics William Labov dialect variation post-vocalic r New York City
  6. historical comparative linguistics Indo-European Proto-language reconstruction Grimm law
  7. pragmatics Grice conversational maxims cooperative principle implicature presupposition
  8. formal semantics truth-conditional semantics lambda calculus Montague grammar
  9. linguistic typology word order language universals Greenberg SOV vs SVO frequency
  10. neurolinguistics language processing Broca area Wernicke aphasia ERP N400 P600

#### Sector 180: Archaeology & Heritage Preservation (`ARCHY`)
- **Inclusion**: Grid excavation trenching, ceramic seriation artifact dating, radiocarbon calibration, and ancient human site preservation.
- **Exclusion**: Exclude prehistoric animal dinosaur fossils or contemporary building architecture (route to PALEO, ARCH).
- **Queries**:
  1. stratigraphic archaeological excavation Harris matrix chronological deposition units
  2. ceramic seriation dating typology pottery sherd rim profile frequency seriation
  3. radiocarbon dating accelerator mass spectrometry AMS calibration curve IntCal20
  4. archaeological ground-penetrating radar GPR subsurface anomaly feature mapping
  5. lithic flintknapping reduction sequence debitage flake refitting chaînes opératoires
  6. bioarchaeology skeletal analysis stable isotope bone collagen paleodiet migration
  7. zooarchaeology faunal analysis minimum number of individuals MNI butchery marks
  8. paleoethnobotany archaeobotanical flotation seed phytolith pollen environmental recovery
  9. UNESCO World Heritage site nomination criteria outstanding universal value conservation
  10. underwater maritime archaeology shipwreck acoustic sonar photogrammetry excavation

#### Sector 181: Fine Arts & Studio Painting/Sculpture (`FINE`)
- **Inclusion**: Studio oil and acrylic painting techniques, sculptural bronze casting, chiaroscuro shading, canvas priming, and fine art gallery exhibitions.
- **Exclusion**: Exclude commercial digital advertising graphics or museum historical curating (route to GRPH, MUSE).
- **Queries**:
  1. oil painting glazing techniques fat-over-lean rule walnut oil vs linseed medium
  2. lost-wax bronze casting ceramic shell mold investment sprues chasing patina
  3. chiaroscuro shading volume modeling tonal values Caravaggio tenebrism method
  4. traditional canvas stretching priming rabbit-skin glue gesso linen warp tension
  5. fresco painting buon fresco wet lime plaster pigment absorption intonaco layer
  6. sculpture marble carving pointing machine transfer from clay maquette to stone
  7. printmaking traditional copper plate intaglio etching acid bath aquatint biting
  8. watercolor transparent wash wet-on-wet technique gum arabic granulation cold-pressed
  9. compositional harmony golden ratio dynamic symmetry armature in canvas painting
  10. tempera painting egg yolk binder pigment grinding illumination on wood panel

### Education, Business & Logistics

#### Sector 182: Higher Education Administration (`HIED`)
- **Inclusion**: University faculty tenure processes, collegiate institutional accreditation, endowment fund oversight, and university registrar course scheduling.
- **Exclusion**: Exclude primary school elementary classroom lesson plans or corporate employee training (route to K12E, TRNG).
- **Queries**:
  1. university faculty tenure and promotion dossier evaluation peer review standards
  2. collegiate institutional regional accreditation Higher Learning Commission compliance criteria
  3. university endowment fund spending rate intergenerational equity asset allocation
  4. academic registrar course scheduling room optimization classroom utilization metrics
  5. student retention predictive modeling early intervention alerts at-risk undergraduates
  6. higher education Title IX compliance grievance procedures investigator training
  7. university strategic enrollment management discount rate tuition elasticity modeling
  8. faculty governance university senate committee structure shared governance model
  9. higher education research sponsored programs office indirect cost F&A rate negotiation
  10. alumni giving annual fund participation rates capital campaign feasibility study

#### Sector 183: K-12 Education & Classroom Pedagogy (`K12E`)
- **Inclusion**: Elementary/secondary lesson planning, classroom differentiated instruction, state curriculum testing standards, and teacher rubrics.
- **Exclusion**: Exclude university tenure boards or corporate employee workshops (route to HIED, TRNG).
- **Queries**:
  1. differentiated instruction strategies scaffolding reading comprehension elementary classroom
  2. formative assessment rubrics exit tickets check for understanding learning target
  3. Universal Design for Learning UDL multiple means of representation engagement expression
  4. classroom management proactive behavioral expectations restorative justice circles
  5. standards-based grading vs traditional letter grading mastery progression assessment
  6. guided reading leveled literacy intervention running records decoding fluency
  7. inquiry-based science 5E instructional model engage explore explain elaborate evaluate
  8. math conceptual understanding concrete representational abstract CRA model Singapore math
  9. parent teacher conference preparation progress monitoring data portfolio review
  10. social emotional learning SEL curriculum integration self-regulation CASEL framework

#### Sector 184: Educational Technology & E-Learning (`EDTK`)
- **Inclusion**: Learning Management Systems (LMS), SCORM course compliance, asynchronous online educational delivery, and automated quiz evaluation.
- **Exclusion**: Exclude physical in-person classroom teaching or general software programming (route to K12E, WEBD).
- **Queries**:
  1. SCORM vs xAPI Experience API Tin Can learning standard compliance LMS integration
  2. Canvas LMS automated assignment grading rubrics SpeedGrader gradebook sync
  3. gamified learning mechanics badge progression leaderboard educational engagement
  4. asynchronous online course design Quality Matters rubric accessibility standards
  5. student response systems interactive classroom polling Mentimeter Kahoot pedagogy
  6. adaptive learning algorithms knowledge space theory personalized math practice
  7. proctoring software AI facial verification browser lockdown academic integrity
  8. microlearning video module length cognitive load theory chunking 6-minute retention
  9. virtual classroom WebRTC interactive digital whiteboard breakout room workflows
  10. learning analytics dashboard LMS login frequency time-on-task student drop prediction

#### Sector 185: Special Education & Adaptive Learning (`SPED`)
- **Inclusion**: Individualized Education Programs (IEP), neurodiverse learning accommodations, assistive speech communication devices, and sensory classroom setups.
- **Exclusion**: Exclude clinical pediatric medical surgeries or standard mainstream curriculum (route to PEDS, K12E).
- **Queries**:
  1. Individualized Education Program IEP measurable annual goals present levels PLOP
  2. autism spectrum classroom sensory processing breaks visual schedule PECS communication
  3. dyslexia Orton-Gillingham structured multisensory literacy phonemic awareness
  4. assistive technology AAC speech-generating augmentative communication devices
  5. behavior intervention plan BIP functional behavior assessment FBA target behaviors
  6. least restrictive environment LRE co-teaching inclusion vs resource room models
  7. Section 504 accommodation plan extended testing time preferential seating guidelines
  8. transition planning IEP post-secondary vocational training life skills milestones
  9. occupational therapy classroom accommodations sensory seating pencil grip weighted vest
  10. deaf hard-of-hearing classroom FM soundfield systems sign language interpreter integration

#### Sector 186: Corporate Training & Workforce Development (`TRNG`)
- **Inclusion**: Enterprise employee onboarding programs, professional certification bootcamps, corporate leadership coaching, and workforce skill gap assessments.
- **Exclusion**: Exclude accredited degree university administration or primary schools (route to HIED, K12E).
- **Queries**:
  1. Kirkpatrick four-level training evaluation model reaction learning behavior results
  2. corporate employee onboarding 30-60-90 day milestone curriculum design
  3. ADDIE instructional design model analysis design development implementation evaluation
  4. leadership competency framework emotional intelligence executive coaching rubrics
  5. corporate compliance training mandatory harassment cybersecurity completion tracking
  6. sales enablement training consultative selling objection handling roleplay workshops
  7. skills gap matrix workforce capability assessment upskilling career pathways
  8. train-the-trainer facilitation workshop adult learning theory andragogy principles
  9. blended learning corporate program combining instructor-led and self-paced modules
  10. training ROI return on investment Phillips five-level methodology monetary benefit

#### Sector 187: Human Resources & Talent Acquisition (`HRTA`)
- **Inclusion**: Applicant Tracking Systems (ATS), structured hiring candidate interviews, employee compensation benchmarking, and corporate benefit administration.
- **Exclusion**: Exclude formal labor union strike litigation or employee classroom training (route to LABR, TRNG).
- **Queries**:
  1. structured behavioral interview scoring guide STAR method candidate evaluation
  2. applicant tracking system ATS resume parsing keyword matching candidate pipeline
  3. employee compensation salary benchmarking percentile bands total rewards package
  4. talent acquisition sourcing passive technical candidates LinkedIn Boolean search strings
  5. employee turnover retention analytics survival analysis voluntary vs involuntary churn
  6. employee performance appraisal calibration 9-box talent matrix succession planning
  7. employer branding value proposition EVP recruitment marketing campaign metrics
  8. employee benefits open enrollment design high deductible health plan HDHP with HSA
  9. onboarding new hire satisfaction survey Net Promoter Score eNPS measurement
  10. OFCCP affirmative action compliance applicant flow log tracking adverse impact 4/5ths

#### Sector 188: Organizational Behavior & Change Management (`ORGB`)
- **Inclusion**: Corporate culture transformation frameworks, workplace psychological safety, team leadership dynamics, and post-merger integration culture surveys.
- **Exclusion**: Exclude technical IT deployment automation or statutory labor laws (route to SRE, LABR).
- **Queries**:
  1. Kotter eight-step change management model establishing urgency coalition creation
  2. psychological safety in teams Amy Edmondson survey index open error reporting
  3. organizational culture assessment instrument OCAI competing values framework
  4. transformational vs transactional leadership styles subordinate intrinsic motivation
  5. Prosci ADKAR model awareness desire knowledge ability reinforcement change readiness
  6. post-merger cultural integration mitigating culture clash cross-functional teams
  7. matrix organization structure dual-reporting lines conflict resolution mechanisms
  8. employee engagement Gallup Q12 survey actionable team feedback interventions
  9. job characteristics model Hackman Oldham task significance autonomy job satisfaction
  10. workplace organizational silence psychological contract breach overcoming employee cynicism

#### Sector 189: Supply Chain Management & Strategic Sourcing (`SCM`)
- **Inclusion**: Commercial private-sector supply chain management, supplier risk scorecards, industrial procurement, total cost of ownership, and global inventory flows.
- **Exclusion**: Exclude government public-sector procurement, Federal Acquisition Regulation (FAR) compliance, and public competitive sealed bidding (route to PROC).
- **Queries**:
  1. supplier scorecards evaluating quality delivery cost sustainability supplier KPIs
  2. Kraljic matrix portfolio strategic sourcing leverage bottleneck critical non-critical items
  3. total cost of ownership TCO landed cost calculation global supplier comparison
  4. economic order quantity EOQ formula holding cost ordering cost trade-off calculation
  5. bullwhip effect supply chain demand distortion variance amplification mitigation
  6. sales and operations planning S&OP consensus demand supply alignment monthly cycle
  7. supplier relationship management SRM collaborative joint innovation vendor audits
  8. strategic contract negotiation volume tier rebates master service agreement terms
  9. supply chain resilience dual-sourcing nearshoring geopolitical disruption risk
  10. vendor managed inventory VMI minimum-maximum stock levels consignment inventory

#### Sector 190: Freight Transportation & Global Shipping (`FRGT`)
- **Inclusion**: Ocean intermodal container shipping lines, commercial air cargo pallets, cross-border customs declarations, and freight forwarding logistics.
- **Exclusion**: Exclude local residential courier doorstep delivery or temperature-controlled food reefers (route to LMLOG, COLD).
- **Queries**:
  1. ocean freight container 20ft 40ft TEU capacity weight payload limits booking
  2. air cargo volumetric dimensional weight calculation IATA factor 6000 vs 5000
  3. Incoterms 2020 rules FOB vs CIF vs DDP buyer seller cost risk transfer point
  4. bill of lading ocean B/L negotiable original vs sea waybill release cargo delivery
  5. customs commercial invoice Harmonized Tariff Schedule HTS code classification duty
  6. intermodal rail container well car double-stack rail freight terminal transfer
  7. freight forwarder non-vessel operating common carrier NVOCC house vs master B/L
  8. drayage port container chassis availability detention and demurrage fee mitigation
  9. less-than-truckload LTL freight density NMFC freight class determination shipping
  10. hazardous materials hazmat dangerous goods DG declaration IMDG maritime shipping

#### Sector 191: Warehouse Automation & Fulfillment (`WHS`)
- **Inclusion**: Automated Storage and Retrieval Systems (ASRS), barcode pallet scanning conveyors, warehouse slotting optimization, and pick-and-pack fulfillment.
- **Exclusion**: Exclude long-distance ocean shipping vessels or residential van delivery (route to FRGT, LMLOG).
- **Queries**:
  1. automated storage and retrieval systems ASRS stacker crane cycle time throughput
  2. warehouse slotting optimization velocity ABC product placement travel time reduction
  3. pick-and-pack fulfillment batch picking vs zone picking vs wave picking comparison
  4. pallet racking selective rack vs drive-in rack vs push-back rack storage density
  5. automated guided vehicle AGV vs autonomous mobile robot AMR pallet transport
  6. barcode scanning warehouse management system WMS RF gun inventory cycle count
  7. conveyor sortation shoe sorter vs cross-belt sorter items per hour sortation rate
  8. goods-to-person G2P workstation design ergonomic pick rate bins per hour
  9. cross-docking inbound container direct transfer outbound truck zero storage
  10. pallet stretch wrapping tension turntable wrapping machine containment force

#### Sector 192: Last-Mile Delivery & Urban Logistics (`LMLOG`)
- **Inclusion**: Urban delivery route vehicle dispatching heuristics, automated parcel locker networks, courier doorstep confirmation, and local micro-hubs.
- **Exclusion**: Exclude transoceanic container shipping or raw warehouse pallet stacking (route to FRGT, WHS).
- **Queries**:
  1. vehicle routing problem with time windows VRPTW heuristic genetic algorithm dispatch
  2. urban micro-fulfillment centers MFC dark stores 15-minute grocery delivery logistics
  3. courier parcel lockers automated electronic locker drop-off first-attempt success
  4. last-mile delivery driver mobile app route optimization turn-by-turn stop sequencing
  5. doorstep delivery photo proof of delivery geofencing GPS timestamp validation
  6. failed delivery rate redelivery cost reduction customer SMS delivery notifications
  7. crowdsourced gig economy delivery driver dispatch dynamic surge delivery pricing
  8. electric delivery van fleet charging depot scheduling night-time charge optimization
  9. cargo bike last-mile urban logistics pedestrian zone delivery accessibility
  10. reverse logistics parcel return pickup label generation drop-off retail network

#### Sector 193: E-Commerce Operations & Digital Merchandising (`ECOM`)
- **Inclusion**: Online digital storefront product catalogs, shopping cart conversion optimization, marketplace merchant seller rules, and digital SKU management.
- **Exclusion**: Exclude brick-and-mortar physical cash register lines or warehouse forklift routes (route to RETL, WHS).
- **Queries**:
  1. e-commerce checkout funnel conversion rate optimization cart abandonment recovery
  2. product information management PIM multi-channel product catalog syndication
  3. marketplace merchant seller rating buy box algorithm pricing fulfillment speed
  4. digital visual merchandising homepage product collection grid sorting bestseller
  5. e-commerce product reviews UGC user generated content moderation and SEO schema
  6. dynamic pricing algorithms competitor price scraping elasticity price adjustments
  7. cross-selling and upselling product recommendation algorithms collaborative filtering
  8. inventory allocation multi-warehouse distributed fulfillment split shipment reduction
  9. e-commerce return rate reduction virtual sizing size charts customer fit feedback
  10. omnichannel buy online pick up in store BOPIS inventory reservation accuracy

#### Sector 194: Retail Store Management & Merchandising (`RETL`)
- **Inclusion**: Physical brick-and-mortar store planograms, store inventory loss prevention shrinkage, cashier shift staffing, and retail foot-traffic analytics.
- **Exclusion**: Exclude purely digital online websites or bulk ocean freight shipping (route to ECOM, FRGT).
- **Queries**:
  1. retail planogram visual shelf space allocation eye-level product placement software
  2. retail store inventory shrinkage loss prevention electronic article surveillance EAS tags
  3. store foot-traffic heatmaps computer vision shopper path dwell time analytics
  4. cashier shift scheduling customer traffic queueing theory labor optimization
  5. retail point of sale POS hardware terminal barcode scanner drawer reconciliation
  6. store visual merchandising endcap display promotional signage impulse buy zones
  7. retail markdown optimization clearance pricing inventory liquidation cadence
  8. mystery shopper audits retail store cleanliness customer greeting compliance
  9. cross-merchandising complementary products adjacent placement basket size growth
  10. brick-and-mortar retail store opening closing checklist cash audit procedures

#### Sector 195: Hospitality Management & Lodging (`HOSP`)
- **Inclusion**: Hotel property management systems (PMS), guest room night yield pricing, hotel front-desk concierge operations, and housekeeping scheduling.
- **Exclusion**: Exclude restaurant kitchen food prep and cooking or commercial flight cockpits (route to REST, AVIA).
- **Queries**:
  1. hotel property management system PMS room reservation check-in housekeeping status
  2. hotel revenue management RevPAR revenue per available room dynamic yield pricing
  3. hotel housekeeping room turnaround inspection checklist 30-minute standard
  4. hotel concierge VIP guest profile personalization amenity preference tracking
  5. online travel agency OTA commission rates direct hotel booking loyalty incentives
  6. hotel guest satisfaction Net Promoter Score NPS TripAdvisor review response management
  7. hotel night audit daily financial closing room tax reconciliation PMS rollover
  8. boutique hotel guest experience sensory design customized lobby scent lighting
  9. hotel group sales banquet event order BEO catering room block attrition clause
  10. hospitality staff guest service de-escalation service recovery empowerment protocol

#### Sector 196: Restaurant & Food Service Operations (`REST`)
- **Inclusion**: Commercial restaurant line cook prep times, restaurant point-of-sale (POS) kitchen tickets, food ingredient recipe costing, and dining table turnover.
- **Exclusion**: Exclude industrial food canning factories or hotel guest room reservations (route to FOOD, HOSP).
- **Queries**:
  1. restaurant food cost percentage recipe costing plate gross profit margin calculation
  2. commercial kitchen expediter line ticket timing cook order preparation pacing
  3. restaurant point of sale POS kitchen display system KDS table layout status
  4. restaurant inventory pars food waste tracking portion control scales scoops
  5. table turnover time optimization reservations vs walk-ins waitlist management
  6. health department restaurant food inspection critical violations temperature logs
  7. restaurant labor cost percentage prime cost food plus labor target benchmarks
  8. menu engineering Boston Consulting Matrix stars plowhorses dogs puzzles profitability
  9. front of house restaurant host server sidework shift checklist tip pooling rules
  10. restaurant catering prep sheets bulk batch cooking warming holding equipment

#### Sector 197: Customer Support & Service Operations (`CSUP`)
- **Inclusion**: Customer support ticketing SLAs, omnichannel contact center queue routing, customer satisfaction (CSAT) surveys, and dispute escalation.
- **Exclusion**: Exclude internal company employee HR hiring or paid commercial ad buying (route to HRTA, ADVT).
- **Queries**:
  1. customer support ticketing SLA service level agreement first response time resolution
  2. omnichannel contact center queue routing skills-based agent distribution IVR
  3. customer satisfaction score CSAT vs customer effort score CES survey methodology
  4. support ticket escalation workflow Tier 1 helpdesk to Tier 3 engineering bug triage
  5. customer self-service knowledge base article creation search deflection rate
  6. contact center workforce management WFM Erlang C call arrival staffing formula
  7. customer churn risk prediction sentiment analysis on support ticket chat logs
  8. support agent quality assurance QA scorecard rubric call recording review
  9. ticket categorization taxonomy tagging bug feature request billing cancellation
  10. de-escalating angry customer complaints L.A.S.T. listen apologize solve thank framework

#### Sector 198: Facilities & Commercial Property Management (`FACM`)
- **Inclusion**: Commercial office lease tenant fit-outs, building janitorial and security service contracts, preventative building maintenance, and elevator upkeep.
- **Exclusion**: Exclude high-level real estate REIT investment portfolio dividends or structural foundation calculations (route to REIT, CIVL).
- **Queries**:
  1. preventative maintenance scheduling HVAC chillers boilers computerized CMMS
  2. commercial office tenant lease buildout tenant improvement TI allowance management
  3. building janitorial cleaning contract scope of work green cleaning standards
  4. facilities energy management automated building management system BMS setback schedules
  5. commercial building life safety fire alarm wet pipe sprinkler annual testing NFPA 25
  6. office space planning hot desking hybrid workspace desk booking software utilization
  7. commercial property elevator maintenance service contract response time entrapment
  8. roof inspection preventative maintenance commercial EPDM TPO membrane puncture repair
  9. parking garage access control gate readers revenue collection facilities upkeep
  10. commercial property capital expenditure CapEx budgeting 10-year reserve replacement

#### Sector 199: Library & Information Science (`LIBR`)
- **Inclusion**: Dewey Decimal and Library of Congress classification, bibliographic metadata indexing, archival rare manuscript preservation, and reference curation.
- **Exclusion**: Exclude commercial book retail publishing sales or digital relational database SQL storage (route to PUBL, DBMS).
- **Queries**:
  1. Dewey Decimal Classification DDC vs Library of Congress Classification LCC
  2. MARC 21 bibliographic cataloging format leader directory variable data fields
  3. library integrated library system ILS circulation patron hold management RFID checkout
  4. archival preservation rare books acid-free phase boxes deacidification bookbinding
  5. Dublin Core metadata standard 15 core elements digital library curation
  6. academic library collection development faculty monograph journal subscription cost
  7. interlibrary loan ILLiad system copyright compliance CONTU rule of five
  8. reference interview reference librarian reference query clarification RUSA guidelines
  9. open access institutional repository DSpace OAI-PMH metadata harvesting
  10. digital preservation OAIS open archival information system AIP SIP DIP packages

#### Sector 200: Non-Profit & Philanthropic Governance (`NPM`)
- **Inclusion**: Non-profit organization governance, 501(c)(3) tax-exempt status compliance, philanthropic donor stewardship, fundraising campaigns, and charitable grant reporting.
- **Exclusion**: Exclude for-profit commercial corporate income tax calculations, multinational transfer pricing, and corporate deferred tax assets (route to TAX).
- **Queries**:
  1. IRS Form 990 annual information return public inspection governance policies
  2. charitable donor stewardship major gift moves management cultivation solicitation
  3. non-profit board of directors fiduciary duty governance vs executive management line
  4. grant proposal writing statement of need theory of change SMART grant objectives
  5. annual fundraising gala silent auction sponsor tier benefit fulfillment planning
  6. donor-restricted funds GAAP accounting net assets with donor restrictions release
  7. volunteer management program recruitment background checks orientation retention
  8. program evaluation logic models inputs activities outputs outcomes impact
  9. planned giving bequest wills charitable gift annuities marketing donor relations
  10. non-profit financial sustainability fundraising cost efficiency ratio Charity Navigator
