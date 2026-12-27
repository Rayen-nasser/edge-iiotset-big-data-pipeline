# Edge-IIoTset Big Data Analytics Project

## Overview
This project implements a complete end‑to‑end Big Data pipeline for the **Edge‑IIoTset** cybersecurity dataset. It demonstrates:

* **Data Acquisition** – Download and explore a 1.5 M‑row, 97‑column CSV dataset.
* **Distributed Storage** – Store raw data in **Hadoop HDFS** (pseudo‑distributed) on WSL.
* **Distributed Processing** – Clean, aggregate, and serialize data using **PySpark** (local mode).
* **Analytics** – Perform complex aggregations and class‑distribution analysis with **Spark SQL**.
* **Containerization** – Package the Spark application in a **Docker** image.
* **Orchestration** – Deploy the job as a **Kubernetes Job** on **Minikube**.

The pipeline is fully reproducible, scalable, and ready for cloud‑native deployment.

---

## Project Structure

```
big_data_examn_tp/
├── dataset/                     # Raw Edge‑IIoTset CSV (uploaded to HDFS)
├── output/                      # Cleaned CSV & Parquet files
│   ├── cleaned_csv/
│   └── cleaned_parquet/
├── src/                         # Source code
│   ├── exploration.py           # Pandas EDA
│   ├── cleaning.py              # PySpark data cleaning & aggregation
│   └── analysis.py              # Spark SQL analytical queries
├── docker/
│   └── Dockerfile               # Docker image definition
├── k8s/
│   └── k8s-job.yaml             # Kubernetes Job manifest
├── reports/
│   └── final_report.md          # Comprehensive project report
└── README.md                    # This file
```

---

## Prerequisites

| Component | Version | Notes |
|-----------|---------|-------|
| **Ubuntu** (WSL) | 26.04 | Running in a Linux subsystem |
| **Python** | 3.10+ | Inside a virtual environment (`.venv`) |
| **Java** | OpenJDK 17 | Required by Hadoop & PySpark |
| **Hadoop** | 3.3.6 | Pseudo‑distributed mode |
| **PySpark** | 4.2.1 | Runs in `local[*]` mode |
| **Docker** | 29.10.2 | Desktop integration with WSL (enabled) |
| **Minikube** | 1.39.0 | Uses Docker driver |
| **kubectl** | 1.38.0 | Kubernetes CLI |
| **Git** | any | For version control |

---

## Setup Steps

### 1. Clone / Create Project Directory
```bash
mkdir -p ~/projects/big_data_examn_tp
cd ~/projects/big_data_examn_tp
# (copy the existing files from the repo or create them as described)
```

### 2. Create Python Virtual Environment
```bash
python3 -m venv .venv
source .venv/bin/activate
pip install --upgrade pip
pip install pandas numpy pyspark pyarrow
```

### 3. Install Hadoop (Pseudo‑distributed)

1. Download Hadoop 3.3.6 tarball.
2. Extract to a folder (e.g., `~/hadoop`).
3. Set `JAVA_HOME` and update `PATH` in `~/.bashrc`:
   ```bash
   export JAVA_HOME=/usr/lib/jvm/java-17-openjdk-amd64
   export PATH=$JAVA_HOME/bin:$PATH
   ```
4. Create required directories:
   ```bash
   mkdir -p $HOME/hadoop/data/namenode
   mkdir -p $HOME/hadoop/data/datanode
   mkdir -p $HOME/hadoop/logs
   ```
5. Copy the provided `hadoop/etc/hadoop/core-site.xml` and `hdfs-site.xml` into `$HADOOP_CONF_DIR`.
6. Format the NameNode once:
   ```bash
   $HADOOP_HOME/bin/hadoop namenode -format
   ```
7. Start HDFS daemons:
   ```bash
   $HADOOP_HOME/sbin/start-dfs.sh
   ```

### 4. Upload Dataset to HDFS
```bash
hdfs dfs -mkdir -p /edge-iiotset/dataset
hdfs dfs -put dataset/train.csv /edge-iiotset/dataset/
```

### 5. Verify Docker Desktop Integration
```bash
docker context use desktop-linux
docker info
```
If `docker info` succeeds, the WSL‑Docker bridge is ready.

---

## Running the Pipeline Locally (Docker)

### Build the Docker Image
```bash
docker build -t edge-iiotset-spark:latest -f docker/Dockerfile .
```

### Run the Container (mounts for data & output)
```bash
docker run --rm \
  -v "$(pwd)/dataset:/app/dataset" \
  -v "$(pwd)/output:/app/output" \
  edge-iiotset-spark:latest
```

The container will:
1. Load `train.csv` from HDFS (via the mounted volume).
2. Execute `src/cleaning.py` (PySpark job).
3. Write cleaned CSV & Parquet files to `output/`.
4. Exit automatically (`--rm`).

---

## Running the Pipeline on Kubernetes (Minikube)

### 1. Start Minikube
```bash
minikube start --driver=docker
```

### 2. Build the Docker image inside Minikube
```bash
eval $(minikube -p minikube docker-env)   # point Docker CLI to Minikube daemon
docker build -t edge-iiotset-spark:latest -f docker/Dockerfile .
```

### 3. Deploy the Job
```bash
kubectl apply -f k8s/k8s-job.yaml
```

### 4. Monitor Execution
```bash
kubectl get jobs               # job status
kubectl get pods               # pod lifecycle
kubectl logs job/edge-iiotset-spark-job -f   # live logs
```

The job will process the dataset, produce the same cleaned outputs in the mounted `output/` directory (accessible from the host), and then terminate.

---

## Expected Results

* **Cleaned CSV** → `output/cleaned_csv/edge_iiotset_cleaned.csv`
* **Cleaned Parquet** → `output/cleaned_parquet/edge_iiotset_cleaned.parquet`
* **Top‑Attack Report** → `output/statistics/top_attacks_sql.csv`
* **Exploration Report** → `output/statistics/exploration_report.txt`

The Spark SQL analysis reports that **71.41 %** of traffic is *Normal* and **28.59 %** is *Attack* traffic, with the most frequent attack types being **DDoS_UDP**, **DDoS_ICMP**, **SQL_injection**, and **Vulnerability_scanner**.

---

## How to Use This Repository

1. **Read** the `final_report.md` for a detailed narrative.
2. **Run** the steps in the **Setup** section to reproduce the entire pipeline.
3. **Modify** `src/cleaning.py` or `src/analysis.py` to experiment with new transformations.
4. **Extend** the Dockerfile or Kubernetes manifest to add resources, environment variables, or additional stages.
5. **Push** this repository to GitHub and share the link—others can clone, run, and verify the pipeline instantly.

---

## License

This project is licensed under the **MIT License** – feel free to use, modify, and distribute it for academic or commercial purposes.

---

## Contact

For questions or collaboration, please open an issue or reach out via email at **rayen.nasser.dev@gmail.com**.

--- 

*Happy Big Data hacking!* 🚀
