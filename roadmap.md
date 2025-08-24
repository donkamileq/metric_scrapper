# 📊 Course: Linux System Performance Monitoring (CPU / Memory / Disks)

This course combines **theory** with **practice in Python (Jupyter)**.  
We use data from `/proc/*` and compare with system tools.  
Default visualization: **Matplotlib** (optionally Plotly for interactivity).

---

## 🗺️ Roadmap

### Chapter 1 — System Fundamentals

**Goal:** Understand where CPU/RAM/I/O metrics come from, how to compute them from `/proc`, visualize, and compare with standard Linux tools.

- **Lab 1.1 — CPU from `/proc/stat`: fields and percentages**  
- **Lab 1.2 — Memory from `/proc/meminfo`: used vs available**  
- **Lab 1.3 — Disks from `/proc/diskstats`: IOPS, MB/s, latency**

### Chapter 2 — Diagnosis and Problem Analysis (Intermediate)

**Goal:** Recognize bottlenecks, combine metrics, profile CPU/processes, analyze behavior over time.

- **Lab 2.1 — CPU-bound: profiling with `perf` and `strace`**  
- **Lab 2.2 — Memory pressure: page faults, swap, OOM**  
- **Lab 2.3 — I/O-bound: `blktrace`, queues, extended metrics**  
- **Lab 2.4 — Holistic view: `sysstat (sar)` + custom sampler**

### Chapter 3 — Advanced Monitoring: Kernel, eBPF, Flame Graphs

**Goal:** Enter kernel space, trace events, build custom probes.

- **Lab 3.1 — eBPF basics: bcc-tools in practice**  
- **Lab 3.2 — bpftrace scripts for CPU/I/O**  
- **Lab 3.3 — Flame Graphs with `perf`**  
- **Lab 3.4 — ftrace / trace-cmd for kernel tracing**

### Chapter 4 — (Optional) Integration and Observability at Scale

**Goal:** Build a scalable monitoring system for multiple hosts.

- **Lab 4.1 — Prometheus + node_exporter**  
- **Lab 4.2 — Grafana dashboards and alerts**  
- **Lab 4.3 — From notebook to CLI monitoring tool**

---

## 🎯 Course Objectives
- Understand **how Linux measures and reports system metrics**.  
- Learn to **parse `/proc` in Python** and compute metrics.  
- Create **charts and visualizations of trends**.  
- Compare results with system tools (`mpstat`, `free`, `iostat`).  
- End with a complete **educational notebook/guide**.

---

## ✅ Structure of each lab
1. **Theory** — concepts, definitions, formulas, reference to `/proc` and Linux tools.  
2. **Practice** — Python functions for reading, calculations, visualizations.  
3. **Exercises** — tasks, comparisons with Linux tools, mini-projects.
