# Akasha Discovery Workstation — Short Build Checklist

**Hard ceiling:** $10,000 total landed cost.  
**Operator:** One person.  
**Recurring costs:** None. No subscriptions or required paid cloud services.  
**Platform:** Linux-first. No macOS. No dependence on Intel graphics.  
**Status:** Planning checklist, not authorization to purchase.

## 1. Design target

- [ ] One repairable AMD-based Linux workstation.
- [ ] High-end 16-core desktop CPU class; avoid expensive many-core workstation platforms unless measured workloads justify them.
- [ ] One NVIDIA discrete GPU: 24 GB VRAM minimum, 32 GB preferred; verify exact Linux/CUDA support.
- [ ] 128 GB RAM minimum; target 192 GB if motherboard/QVL stability is proven. Prefer ECC only when genuinely supported.
- [ ] Motherboard with 3+ M.2 slots, sufficient SATA, good BIOS support, and 2.5 Gb Ethernet.
- [ ] Airflow-focused case, quality cooler, reputable PSU sized for exact GPU, no proprietary control requirement.
- [ ] 2 TB system NVMe + 4 TB research/scratch NVMe.
- [ ] 2 × 12–16 TB internal archive drives (mirror optional; not a backup).
- [ ] 18–24 TB external backup device, normally disconnected.
- [ ] 32-inch 4K IPS-class monitor; readable at 150% scaling.
- [ ] UPS sized for tower + monitor and safe shutdown.
- [ ] Standard keyboard, mouse, cables, and recovery media.

## 2. Budget envelope

| Category | Allowance |
|---|---:|
| Tower | $5,400 |
| NVMe storage | $650 |
| Internal archive drives | $550 |
| External backup | $450 |
| Monitor | $500 |
| UPS | $300 |
| Peripherals/accessories | $150 |
| Tax, shipping, price variance, reserve | $2,000 |
| **Total ceiling** | **$10,000** |

- [ ] Calculate actual landed total before ordering.
- [ ] Keep reserve unspent unless required.
- [ ] No subscription or mandatory cloud expense.

## 3. Compatibility checks before purchase

- [ ] CPU supported by exact motherboard/BIOS.
- [ ] RAM kit validated against motherboard QVL; ECC behavior verified, not assumed.
- [ ] GPU supported by selected Linux kernel and driver.
- [ ] GPU physical dimensions and connector clearance verified.
- [ ] PSU capacity, native connectors, and transient headroom verified.
- [ ] Case fits GPU, cooler, drives, and airflow.
- [ ] UPS watt capacity and runtime verified.
- [ ] Warranty, return policy, and current price checked.
- [ ] Total after tax/shipping remains below $10,000.

## 4. Linux and software policy

- [ ] Select current supported Ubuntu LTS by default, or Debian stable if exact hardware/driver support is confirmed.
- [ ] Full-disk encryption; standard daily user; firewall enabled.
- [ ] Git, GitHub CLI, SSH, Python, uv, Jupyter, C/C++ tools.
- [ ] Scientific Python: NumPy, SciPy, pandas/Polars, xarray, Dask, SymPy, scikit-learn, statsmodels, PyTorch/JAX as needed.
- [ ] Data tools: DuckDB, SQLite, Parquet/Arrow, HDF5/Zarr/NetCDF.
- [ ] Research tools: Zotero, OCRmyPDF/Tesseract, OpenRefine, API clients, DOI resolvers.
- [ ] Backup: choose one primary tool (restic or Borg); test restore.
- [ ] Local AI runtime only after GPU compatibility test; record model license, version, source, checksum, and quantization.
- [ ] Install specialist software when a real research task needs it; do not preload everything.

## 5. Directory structure

~~~text
~/projects/                 # Git repositories and active code
~/research/
  00-inbox/                 # newly found, not accepted
  01-sources/               # citations, metadata, source records
  02-raw/                   # original files; immutable
  03-working/               # temporary/normalized copies
  04-derived/               # processed data
  05-results/               # findings, reports, figures
  06-notebooks/              # reproducible investigations
  07-models/                 # local models + metadata
  08-indexes/                # rebuildable indexes
  09-archive/                # curated completed packages
  _manifests/                # checksums and inventories
~/lab/                       # environments, scripts, containers, scratch
~/backups/                   # restore reports only
~~~

## 6. Research provenance

For every retained item record:
- [ ] Title, creator, institution/custodian, stable ID, URL/DOI.
- [ ] Version/date, retrieval date, language, format, size.
- [ ] License, access state, attribution, acquisition method/query.
- [ ] Original filename/path and checksum.
- [ ] Raw/working/derived status and processing history.
- [ ] Environment, parameters, quality limits, missingness, citation.

## 7. Backup and recovery

- [ ] Working copy + independent local backup + second physical copy when feasible.
- [ ] External backup normally disconnected and encrypted.
- [ ] Back up projects, curated data, manifests, notebooks, scripts, environment locks, and necessary configuration.
- [ ] Exclude rebuildable caches/indexes unless there is a reason to preserve them.
- [ ] Restore a complete project and research package to a clean location.
- [ ] Verify checksums and rerun one analysis.
- [ ] Document any missing offsite protection honestly.

## 8. Bring-up sequence

1. [ ] Freeze compatible parts list and landed price.
2. [ ] Assemble; record serials/invoices.
3. [ ] Update firmware; run memory, CPU, GPU, and storage tests.
4. [ ] Install Linux, encryption, updates, firewall, GPU driver.
5. [ ] Configure UPS safe shutdown and test power-loss response.
6. [ ] Create directories, Git, Python/uv, Jupyter, core science stack.
7. [ ] Acquire one small open dataset; record source and checksum.
8. [ ] Analyze it reproducibly and create a result.
9. [ ] Back up and restore the complete research package.
10. [ ] Record final hardware/software inventory and recovery procedure.

## Ready means

- [ ] Stable hardware; no memory errors or unexplained crashes.
- [ ] Supported Linux/GPU compute works.
- [ ] No subscription required for core operation.
- [ ] One dataset can be discovered, acquired, verified, cited, and analyzed.
- [ ] One result can be reproduced from a clean environment.
- [ ] Project and research data can be restored and verified.
- [ ] Jimmy can follow the documented routine without a team.

**Rule:** Buy capability, not complexity. The $10,000 is a ceiling, not a target.
