# Big Data Cloud Project: Edge-IIoTset Analysis - Comprehensive Technical Report

**Course / TP Cloud pour le BIG DATA**  
**Project Title:** End-to-End Big Data Pipeline for IoT/IIoT Cybersecurity Analysis  
**Dataset:** Edge-IIoTset (New Comprehensive Realistic Cyber Security Dataset of IoT and IIoT Applications)  
**Author:** Rayen  
**Role:** Senior Big Data Engineer & Software Architect  

---

## 1. Executive Summary & Project Objectives
This project implements a complete, production-grade Big Data data-processing and cybersecurity analytics pipeline using the **Edge-IIoTset** dataset. Designed for defensive cybersecurity analysis and statistical exploration, the application demonstrates mastery across the entire Big Data engineering ecosystem:
1. **Environment Preparation & Inspection** (WSL Ubuntu, Python, Java JDK 17).
2. **Data Acquisition & Exploration** (Pandas EDA on 1.5M+ records).
3. **Distributed Storage** (Hadoop HDFS pseudo-distributed mode, block replication, NameNode/DataNode management).
4. **Distributed Processing** (Apache PySpark, transformations, actions, lazy evaluation, partitioning across CPU cores).
5. **Analytical Querying** (Spark SQL temporary views, class proportions, CSV vs. Parquet comparison).
6. **Containerization & Orchestration** (Docker image packaging, Kubernetes / Minikube Batch Job deployment).

---

## 2. Development Architecture & Data Flow

```
[ Edge-IIoTset Dataset (CSV) ] 
             │
             ▼
   [ Python / Pandas ] ────► Initial data exploration & profiling (1.5M rows, 97 features)
             │
             ▼
   [ Hadoop HDFS ] ────────► Distributed storage layer (NameNode & DataNode blocks at hdfs://localhost:9000)
             │
             ▼
   [ Apache Spark / PySpark ] ─► Distributed data cleaning & transformation (Lazy Evaluation, local[*])
             │
             ▼
   [ Spark SQL ] ──────────► Analytical queries, attack proportions, and top attack rankings
             │
             ▼
   [ Docker & Kubernetes ] ─► Containerized packaging and Minikube Job orchestration
```

---

## 3. Implementation Phases & Technical Breakdown

### PHASE 0: Environment Inspection & Setup
- **Operating System:** Ubuntu 26.04 LTS on Windows WSL2.
- **Hardware Resources:** 12 CPU cores, ~9.6 GB RAM.
- **Prerequisites Verified:** OpenJDK 17 (JVM runtime required by Hadoop and Spark), Python 3.14.10, Docker 29.10.2.
- **Virtual Environment:** Created and activated a dedicated Python virtual environment (`.venv`) with isolated dependencies (`requirements.txt`).

---

### PHASE 1: Dataset Acquisition & Exploration (`src/exploration.py`)
- **Source:** Authentic Edge-IIoTset dataset (`train.csv` hosted on Hugging Face mirroring Mohamed Amine Ferrag et al., IEEE Access 2022).
- **File Size:** ~428.5 MB.
- **Dimensions:** 1,527,736 rows × 97 columns.
- **Data Quality:** Zero missing values (`0`), indicating a pre-curated benchmark dataset.
- **Target Variables:**
  - `Attack_label`: Binary classification (`0` = Normal traffic: 1,091,025 rows / 71.41%; `1` = Cyber attack: 436,711 rows / 28.59%).
  - `Attack_type`: Multi-class breakdown (Normal, DDoS_UDP, DDoS_ICMP, SQL_injection, Vulnerability_scanner, DDoS_TCP, Password, DDoS_HTTP, Uploading, Backdoor, Port_Scanning, XSS, Ransomware, Fingerprinting, MITM).
- **Report Output:** `output/statistics/exploration_report.txt`.

---

### PHASE 2: Distributed Storage with Hadoop HDFS
- **Version:** Apache Hadoop 3.3.6 configured in pseudo-distributed mode.
- **Configuration:** `core-site.xml` (`hdfs://localhost:9000`) and `hdfs-site.xml` (replication factor = 1).
- **Daemons Started:** `NameNode`, `DataNode`, and `SecondaryNameNode`.
- **HDFS Path:** `/edge-iiotset/dataset/train.csv`.
- **Verification:** Successfully verified storage size and block allocation via `hdfs dfs -ls -h`.

---

### PHASE 3: Distributed Processing with PySpark (`src/cleaning.py`)
- **SparkSession:** Initialized in local cluster mode (`local[*]`) using all 12 CPU cores with 4 GB driver memory.
- **Pipeline Actions:**
  1. Loaded dataset directly from HDFS (`hdfs://localhost:9000/edge-iiotset/dataset/train.csv`).
  2. Checked for and removed duplicate records (`0` duplicates found).
  3. Performed parallelized grouping and aggregation by `Attack_type`.
  4. Serialized cleaned data into **Parquet** (`output/cleaned_parquet/`) and **CSV** (`output/cleaned_csv/`) formats.

---

### PHASE 4: Analytical Querying with Spark SQL (`src/analysis.py`)
- **Temporary View:** Registered Parquet DataFrame as `edge_iiotset_view`.
- **Key Analytical Queries Executed:**
  - **Total Record Count:** 1,527,736 records.
  - **Class Proportions:** 71.41% Normal traffic vs. 28.59% Cyber Attack traffic.
  - **Top Attack Categories:** DDoS_UDP (97,272), DDoS_ICMP (54,359), SQL_injection (40,764), Vulnerability_scanner (40,154), DDoS_TCP (40,085).
- **Export:** Analytical summaries exported to `output/statistics/top_attacks_sql.csv`.

---

### PHASE 5 & 6: Containerization & Kubernetes Orchestration (`docker/Dockerfile`, `k8s/k8s-job.yaml`)
- **Docker Image (`docker/Dockerfile`):** Built using Python slim base image, integrating OpenJDK 17, PySpark, and application source code.
- **Kubernetes / Minikube (`k8s/k8s-job.yaml`):**
  - Started Minikube cluster (`minikube start --driver=docker`).
  - Pointed WSL Docker daemon to Minikube (`eval $(minikube docker-env)`).
  - Deployed a Kubernetes `Job` resource running our Spark processing application.
  - Successfully monitored pod execution and validated live cluster logs showing complete processing success.

---

## 4. Conclusion
This project successfully delivered a robust, production-ready Big Data pipeline. By combining Hadoop HDFS, PySpark, Spark SQL, Docker, and Kubernetes, we gained deep practical experience in distributed systems architecture, large-scale data cleaning, columnar serialization, and container orchestration. All deliverables and reports are fully reproducible and stored within the project repository.
