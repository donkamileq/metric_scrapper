# Lab 1.1 — CPU monitoring with `/proc/stat`

## 1. Introduction

The CPU is one of the most critical system resources. Monitoring its usage allows us to:
- detect overloads,
- identify bottlenecks,
- analyze the impact of processes,
- optimize applications.

In this lab you will learn:
1. How to read `/proc/stat` and interpret its fields.  
2. How to calculate CPU utilization percentages.  
3. How to break down time into categories (user, system, idle, iowait).  
4. How to compare your results with Linux tools like `mpstat` or `top`.  

---

## 2. `/proc/stat` — the data source

Linux provides CPU usage data in:

```
/proc/stat
```

The first lines look like this:

```
cpu 2255 34 2290 22625563 6290 127 456 0 0 0
cpu0 1132 34 1441 11311718 3675 127 438 0 0 0
cpu1 1123 0 849 11313845 2615 0 18 0 0 0
```


### Fields
- `cpu` — aggregated values for all cores.  
- `cpu0`, `cpu1`, … — values per core.  

Each number is a **tick (jiffy)** counter since boot.  
Typically 1 jiffy = 1/100 s (depends on kernel config).

**Field order:**
1. `user` – time in user mode.  
2. `nice` – low-priority user processes.  
3. `system` – time in kernel mode.  
4. `idle` – idle time.  
5. `iowait` – waiting for I/O.  
6. `irq` – hardware interrupts.  
7. `softirq` – software interrupts.  
8. `steal` – time stolen by hypervisor.  
9. `guest` – running virtual CPUs.  
10. `guest_nice` – guest with nice priority.  

---

## 3. How to calculate CPU usage?

Values are **cumulative since boot**, not instantaneous.  
To compute percentages, take two samples and calculate differences.

Steps:
1. Read `/proc/stat` at time T1.  
2. Read it again at T2 (e.g., 1s later).  
3. Compute deltas:  
   - `totalΔ = sum(fields_T2) - sum(fields_T1)`  
   - `idleΔ = idle_T2 - idle_T1`  
   - `usage% = 100 * (totalΔ - idleΔ) / totalΔ`  
4. Similarly for `user%`, `system%`, `iowait%`.  

---

## 4. Linux tools

These tools use the same data from `/proc/stat`:
- `mpstat` — reports per-CPU usage.  
- `top` / `htop` — interactive view.  
- `pidstat` — usage per process.  

Example:

```bash
mpstat 1
```

shows CPU usage every second.

## 5. Interpretation

- High user% → apps consuming CPU.
- High system% → kernel is busy (I/O, networking).
- High iowait% → bottleneck in I/O (disk, network).
- High idle% → CPU mostly unused.

## 6. Conceptual exercises

1. Inspect /proc/stat and see which fields change fastest.
2. Why do we need deltas instead of raw values?
3. Run yes > /dev/null & and watch changes in /proc/stat.
4. When could iowait% be very high?

## 7. Summary

- /proc/stat is the primary CPU data source in Linux.
- Values are cumulative since boot → deltas are required.
- Percentages can be computed with simple formulas.
- Results can be compared to mpstat or top.
- Understanding categories helps diagnose performance problems.