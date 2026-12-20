# Akasha Discovery Workstation — Extended Architecture and Build Specification

**Status:** Proposed design baseline; not a purchase order or authorization to spend.  
**Operator:** One person.  
**Hard total ceiling:** **US $10,000**, including computer, storage, display, essential peripherals, UPS, shipping, and applicable tax.  
**Recurring-cost rule:** No subscriptions and no required paid cloud services.  
**Platform:** Linux-first; no macOS. Avoid dependence on Intel graphics.  
**Purpose:** A durable, locally controlled environment for scientific and historical discovery, research-data acquisition, computational experiments, AI-assisted investigation, and preservation.

## 1. Executive decision

Build one capable, serviceable Linux workstation around:

- An AMD desktop CPU with strong single-thread performance and approximately 16 high-performance cores.
- One supported NVIDIA discrete GPU with at least 24 GB VRAM; 32 GB preferred if the market and budget permit. CUDA remains the broadest compatibility path for local AI and many scientific tools. This is a pragmatic starting choice, not a permanent vendor commitment.
- 128 GB RAM minimum; 192 GB target if the exact motherboard and memory configuration are validated. Prefer ECC where it is genuinely supported and affordable; do not sacrifice capacity or stability to obtain an ECC label.
- Separate NVMe devices for operating system/applications and active research/scratch.
- Internal bulk storage for selected datasets, plus independent external backup. A mirror or RAID is not a backup.
- A large, readable display, UPS, and replaceable standard peripherals.
- A mainstream Linux distribution selected at procurement after checking kernel, firmware, GPU driver, and application compatibility.

**Do not buy a dual-GPU system, rack server, Threadripper Pro platform, or huge NAS for the first build.** Those add cost and maintenance before a workload has demonstrated the need. One strong workstation is easier for one person to operate, cool, power, back up, and repair.

The machine is a research instrument, not a trophy. Spend where it removes real bottlenecks: VRAM, RAM, reliable storage, cooling, and recoverability.

## 2. Binding requirements and non-goals

### Requirements

1. Total acquisition cost remains below $10,000 after tax and shipping.
2. No subscriptions, paid AI seat, required cloud account, metered hosted database, or paid hosted backup.
3. Normal research and development remain possible offline after software and datasets are acquired.
4. One person can install, update, back up, restore, and use the system without a team.
5. Prefer free/open-source software and open data while respecting licenses, access restrictions, and attribution.
6. Conventional scientific work remains possible if local AI models are unavailable, too slow, or unsuitable.
7. Hardware is upgradeable and replaceable where practical.
8. Local machine state, GitHub project records, external research sources, and independent backups remain distinct.
9. No single GPU vendor, cloud provider, model host, or application becomes the only route to discovery.
10. Provide a readable desktop experience; support large text and 150% scaling.

### Non-goals for the first machine

- Training frontier-scale foundation models from scratch.
- Replacing national laboratories, university HPC clusters, telescope pipelines, or cloud-scale storage.
- Mirroring the entire Internet or downloading every archive.
- Running a multi-user service, public hosting platform, or always-on agent farm.
- Building a multi-node cluster before a real workload requires it.
- Buying hardware merely because it is the most expensive available.
- Assuming every dataset can legally or technically be downloaded in full.
- Making the operator maintain a complicated server stack for ordinary research.

The workstation should discover remote holdings, inspect metadata, download justified subsets, analyze local working sets, and preserve reproducible results. Very large computations can be prepared locally and, only when justified, submitted to a legitimate external facility or collaborator. Core workflows must not depend on a subscription.

## 3. Budget: hard ceiling, not target

These are planning envelopes, not live quotes. Prices vary by region, availability, generation, and tax. Before purchase, obtain current prices and verify compatibility. If a category overruns, reduce or defer optional capacity; never cross the total ceiling.

| Category | Planning allowance |
|---|---:|
| Main workstation tower (CPU, motherboard, GPU, RAM, case, cooling, PSU) | $5,400 |
| NVMe storage (OS/apps plus active research/scratch) | $650 |
| Internal bulk/archive drives | $550 |
| Independent external backup drive(s) | $450 |
| Monitor and display connection | $500 |
| UPS / surge protection | $300 |
| Keyboard, mouse, cables, small accessories | $150 |
| Shipping, tax, price variance, replacement/contingency reserve | $2,000 |
| **Maximum total** | **$10,000** |

**Procurement rule:** Calculate the actual cart totals, tax, shipping, and required adapters before ordering. The $2,000 reserve is not permission to spend it casually. Keep unused funds unspent. If the tower can be built for less without compromising core requirements, preserve the difference.

**No recurring-cost budget exists.** Do not quietly introduce a subscription, hosted service, or metered API as a required dependency.

## 4. Recommended hardware architecture

### 4.1 CPU and platform

**Target:** AMD desktop-class processor in the high-end 16-core tier, with strong single-thread performance and enough sustained multi-core throughput for compilation, data transformation, simulations, indexing, and concurrent research tools.

Why this tier:
- Many research applications remain sensitive to single-thread performance.
- Parallel data preparation, local services, and scientific workloads benefit from multiple cores.
- A mainstream desktop platform costs materially less and is simpler than a workstation/server platform.
- One operator is unlikely to keep dozens of CPU cores usefully occupied all day.

Do not default to a many-core workstation CPU. Consider a Threadripper-class platform only if a measured workload later demonstrates a need for more PCIe lanes, memory channels, or sustained CPU throughput. It is not the first-build default.

**Acceptance checks:** exact CPU support on the motherboard; BIOS maturity; Linux kernel support; cooler capacity; power draw under sustained load; and no hidden requirement for proprietary management software.

### 4.2 GPU

**Target:** One NVIDIA discrete GPU with 24 GB VRAM minimum and 32 GB preferred, selected from the generation available at purchase.

Why NVIDIA as the initial practical choice:
- CUDA is widely supported across local AI, machine learning, computer vision, and scientific-computing software.
- Documentation and troubleshooting resources are extensive.
- One GPU keeps power, cooling, driver, and physical-installation complexity manageable.

This is not an assertion that NVIDIA is universally superior. AMD GPU compute may be valid where the exact application stack supports ROCm on the exact card and Linux release. Intel graphics is not a design dependency. Integrated graphics may be present on the CPU but is not the compute plan.

**GPU decision checklist:**
- VRAM capacity matters more than gaming frame rate for local model size and many large scientific arrays.
- Verify exact Linux driver support and supported kernel before purchase.
- Verify CUDA toolkit/framework compatibility for intended software versions.
- Check physical card length, thickness, connector clearance, case airflow, and PSU connector requirements.
- Check sustained power, transient spikes, cooling noise, and warranty.
- Do not assume two smaller GPUs combine into one larger pool of VRAM; they usually do not.
- Avoid dual GPU in the first build. Add another only after a real workload and platform/power/cooling analysis justify it.

**If 32 GB exceeds the budget:** choose the best reliable 24 GB card within the tower envelope rather than sacrificing RAM, storage integrity, or the UPS to chase VRAM. Revisit GPU upgrades later.

### 4.3 System memory

**Minimum:** 128 GB.  
**Preferred:** 192 GB if the chosen motherboard's validated DIMM configuration supports it reliably.  
**Stretch:** 256 GB only if pricing, motherboard QVL, memory speed, stability, and budget make it a sound choice.

Large memory helps with multi-gigabyte datasets and intermediate arrays, document/OCR/indexing batches, local databases and graph analysis, virtual machines and isolated environments, concurrent research applications, and reducing excessive swap use.

Prefer ECC UDIMMs if the exact CPU, motherboard, BIOS, and memory kit support ECC operation and expose useful error reporting. Validate actual behavior; a product page saying "ECC supported" is not enough. If reliable ECC is unavailable on the selected consumer platform, prioritize a validated high-capacity kit, stability testing, and robust backups over an expensive platform change.

Do not populate every slot with an unvalidated mixed kit. Buy a matched kit from the motherboard QVL where possible. Run a full memory test before trusting the machine.

### 4.4 Motherboard

Choose a reputable AMD motherboard with:
- documented CPU and memory support;
- at least three M.2 slots, preferably more;
- enough SATA ports for internal archive drives;
- physical PCIe layout suitable for a large GPU and future expansion;
- 2.5 Gb Ethernet minimum;
- reliable BIOS updates and recovery behavior;
- adequate VRM cooling;
- accessible firmware settings;
- Linux-compatible onboard networking where practical.

10 Gb Ethernet is optional, not mandatory. Add it only if there is a real second machine or storage target that can use it. Do not pay for server features that will remain unused.

### 4.5 Storage architecture

Use separate devices for separate failure and performance roles.

| Tier | Suggested initial capacity | Role |
|---|---:|---|
| System NVMe | 2 TB | Linux, applications, environments, logs |
| Research NVMe | 4 TB | active datasets, indexes, temporary processing, model files |
| Internal bulk storage | 2 × 12–16 TB HDD, mirrored if supported | selected research archive and completed project data |
| External backup | 18–24 TB or appropriately sized external drive(s) | independent offline backup |

Capacity is a planning target, not a promise that every dataset fits. Confirm actual drive model, workload rating, warranty, interface, and price at purchase.

Use a mature Linux filesystem with clear recovery tools. A mirrored pair can improve availability, but does not protect against deletion, malware, theft, fire, controller failure, or operator error. Keep an independent backup disconnected when not in use.

A simple initial arrangement is preferable to an elaborate storage pool. If using ZFS, Btrfs, or another advanced filesystem, document its recovery procedure and test restoration before relying on it. Do not introduce complexity solely for fashionable features.

**Storage rules:**
- Keep original downloads immutable where practical.
- Store checksums and source metadata beside retained data.
- Separate raw, normalized, derived, and published outputs.
- Use temporary scratch space for expensive intermediate files.
- Monitor SMART health and filesystem capacity.
- Never let a nearly full system disk become normal operating condition.
- Do not use Git for large raw datasets; use appropriate dataset/versioning tools and keep manifests in Git.

### 4.6 Case, cooling, and power

Choose a roomy airflow-focused case that fits the exact GPU and CPU cooler, has dust filters, accessible drive bays, and no proprietary control dependency.

- Quality air cooling is the default; liquid cooling is not required.
- Use a reputable PSU sized for the exact GPU's sustained and transient power requirements, with correct native connectors and headroom.
- Do not reuse questionable power cables or mix modular PSU cables between models.
- Prioritize airflow and serviceability over glass panels or lighting.
- Include enough fans for controlled intake and exhaust.
- Verify clearance before ordering; GPU dimensions and power cables matter.

### 4.7 UPS and electrical protection

A UPS is part of the workstation, not an optional luxury.

- Select a reputable line-interactive or online UPS with appropriate output waveform and enough real watt capacity for tower and monitor.
- Verify it can support the expected load long enough to save work and shut down cleanly.
- Use supported USB signaling and configure automatic safe shutdown.
- Test a controlled power-loss simulation.
- Replace batteries according to manufacturer guidance.
- Do not plug a laser printer or other high-draw device into battery-backed outlets unless the UPS is explicitly sized for it.

A UPS is not a substitute for backups or safe electrical wiring.

### 4.8 Display and operator peripherals

- One 32-inch 4K IPS-class display is a reasonable starting point; prioritize sharp text, adjustable stand, anti-glare, and comfortable scaling.
- A second display is optional and should be deferred unless workflow proves it useful.
- Use a standard wired keyboard and mouse; no mandatory proprietary software.
- Include required DisplayPort/HDMI cable and any adapter verified for the selected GPU/monitor.
- Set desktop scaling and font sizes for comfortable reading. Test at the operator's preferred 150% zoom/scaling.
- Headset, microphone, webcam, speakers, and document scanner are optional additions only if needed; do not consume contingency reserve before the core machine works.

## 5. Linux operating system and software policy

### 5.1 Distribution strategy

Use one mainstream Linux distribution with predictable security maintenance, good NVIDIA driver availability, a current-enough kernel for selected hardware, broad documentation and package availability, and straightforward recovery.

**Default selection rule:** choose the supported Ubuntu LTS release current at procurement if it offers the cleanest combination of kernel, NVIDIA driver, and AI/scientific software support. Choose Debian stable instead if its hardware support is confirmed and its lower-change operating model materially benefits the stack. Do not distro-hop for entertainment.

Do not freeze a release number in this planning document. Confirm the current supported release, end-of-standard-support date, kernel, GPU driver, and installer before buying.

### 5.2 Software principles

- Free/open-source by default.
- Prefer distribution packages for core OS components and uv/isolated environments for Python projects.
- Avoid installing random system-wide Python packages with administrator privileges.
- Pin or lock environments for reproducible projects.
- Use containers only where they simplify a real dependency problem; do not make Docker a prerequisite for every task.
- Keep source, configuration, and project instructions in Git; keep datasets and secrets out of public repositories.
- No required account-based AI service, subscription, or cloud storage.
- Optional external APIs must have a documented free/anonymous route where available, a local alternative where practical, and an explicit note if usage is limited or registration is required.

### 5.3 Core tool families to prepare

**Development and reproducibility**
- Git, GitHub CLI, SSH, GPG where appropriate.
- Python, uv, JupyterLab, IPython.
- C/C++ toolchain, CMake, Ninja, Rust toolchain when needed.
- R and Julia only when a research workflow needs them.
- pytest, pre-commit, linters, type checkers, documentation tooling.
- Podman or Docker as optional isolation tools.

**Scientific computing**
- NumPy, SciPy, pandas, Polars, xarray, Dask.
- SymPy, mpmath, Numba, JAX and PyTorch where compatible.
- scikit-learn, statsmodels, PyMC/ArviZ.
- Matplotlib, Plotly, napari, NetworkX, igraph.
- Astropy and domain-specific packages installed per project.

**Data and storage**
- SQLite and DuckDB for local analytical work.
- PostgreSQL only when a durable relational service is justified.
- Parquet, Arrow, HDF5, Zarr, NetCDF tools.
- restic or Borg for encrypted backups; select one primary tool and test restores.
- DataLad, DVC, git-annex, or equivalent only where dataset workflow justifies them.

**Research ingestion**
- wget/curl, aria2, API clients, DOI resolvers.
- OCRmyPDF, Tesseract, and document parsing tools.
- Local speech transcription where licensing and hardware permit.
- OpenRefine for data cleaning.
- Zotero for reference management; local library works without paid sync.
- IIIF-compatible viewers and metadata tools.
- Browser tools with separate research profiles and careful download handling.

**Search and knowledge**
- SQLite FTS or PostgreSQL full-text search as a simple initial baseline.
- A local vector index only after a measured semantic-search need exists.
- A graph database only after graph questions outgrow ordinary relational tables and graph libraries.
- Wikidata/ORCID/ROR/DOI identifiers and established metadata standards.
- Portable, documented export formats for notes, records, and indexes.

**AI and local models**
- Select a local inference runtime after GPU/driver compatibility tests.
- Store model files with license, source, version, checksum, quantization, and hardware notes.
- Maintain a model catalog, not a pile of untracked downloads.
- Treat AI as an assistant to evidence handling, not an authority. Preserve citations and source passages for factual claims.
- Local inference is subscription-free, not cost-free: it still consumes energy, maintenance, and hardware capacity.

**Security**
- Full-disk encryption where practical.
- Firewall enabled.
- Automatic security updates or a deliberate update cadence.
- Password manager with encrypted local export/recovery.
- SSH keys protected and backed up securely.
- No secrets in Git, notebooks, shell history, logs, or public issue reports.
- Malware scanning for untrusted downloads and archives.
- Separate browser profile for research downloads.

## 6. Filesystem and project directory architecture

Use a simple, memorable structure. Do not make the operator navigate a maze.

~~~text
/home/operator/
├── Desktop/
├── Documents/
│   ├── inbox/
│   ├── manuals/
│   └── personal/
├── Downloads/
│   └── quarantine/
├── projects/
│   ├── world-seed/
│   ├── miracle-depot/
│   └── <one-directory-per-active-project>/
├── research/
│   ├── 00-inbox/             # newly discovered, not yet accepted
│   ├── 01-sources/           # source records, URLs, citations, metadata
│   ├── 02-raw/               # original acquired files; do not edit in place
│   ├── 03-working/           # normalized and temporary working copies
│   ├── 04-derived/           # processed datasets and generated artifacts
│   ├── 05-results/           # analyses, figures, reports, findings
│   ├── 06-notebooks/         # notebooks tied to specific investigations
│   ├── 07-models/            # model weights and model metadata
│   ├── 08-indexes/           # rebuildable search/vector/graph indexes
│   ├── 09-archive/           # completed, curated research packages
│   └── _manifests/           # inventories, checksums, provenance manifests
├── lab/
│   ├── environments/         # documented environment definitions
│   ├── containers/
│   ├── scripts/
│   └── scratch/              # disposable; never sole copy of important work
├── backups/
│   └── restore-reports/
└── .config/
~~~

The home directory name is illustrative; use the actual Linux account name. Sensitive personal documents remain separate from public project repositories and research collections.

### Data lifecycle

1. **Inbox:** discovered, not trusted or cataloged yet.
2. **Source record:** origin, author/institution, stable identifier, date, license/access, retrieval route, and relevance recorded.
3. **Raw:** original file preserved with checksum; do not overwrite.
4. **Working:** transformations occur on copies with scripts and parameters.
5. **Derived:** outputs link back to source and processing record.
6. **Results:** findings distinguish observation, inference, hypothesis, and uncertainty.
7. **Archive:** completed package includes data dictionary, citations, environment, checksums, and README.

Do not automatically ingest every download into the permanent archive. Apply a human-readable acceptance rule.

## 7. Akasha research record and provenance standard

For each source or dataset, capture at minimum:
- unique local record ID;
- title and description;
- creator, institution, and responsible custodian;
- stable source URL and persistent identifier (DOI, ARK, accession, catalog ID, etc.);
- publication/creation date and version;
- date retrieved;
- language, format, size, and checksum;
- license, terms, access state, and attribution requirements;
- API/query/filters or acquisition method;
- original filename and local path;
- primary/secondary/derived status;
- OCR/transcription/measurement quality where relevant;
- processing code, environment, and parameters;
- limitations, missingness, and known bias;
- citation and source-reliability notes.

A metadata record must distinguish "found" from "downloaded", "downloaded" from "verified", and "verified" from "analyzed". A URL alone is not provenance.

## 8. Security, privacy, and research ethics

- Use a non-admin daily account; elevate privileges only when needed.
- Enable disk encryption and protect recovery keys offline.
- Keep API tokens in an approved local secret store; never commit them.
- Separate personal records from public research and project data.
- Do not collect sensitive personal data without a clear legitimate purpose and safeguards.
- Respect human-subject protocols, cultural/community restrictions, Indigenous data sovereignty, embargoes, licenses, and access agreements.
- Do not bypass paywalls, rate limits, access controls, or contractual terms.
- Treat downloaded archives, notebooks, scripts, and model files as untrusted until inspected.
- Keep a software inventory and remove abandoned or unnecessary services.
- Expose no database, notebook server, SSH service, or dashboard to the public Internet by default.
- Use secure remote access only when there is a specific need and a documented configuration.
- Make backup encryption and recovery-key handling part of the recovery plan.

## 9. Backup and disaster recovery

Use a simple 3-2-1-inspired plan:
- working copy on the workstation;
- local independent backup on an external device, normally disconnected;
- a second independent copy stored at a separate physical location when feasible, using a one-time-purchased device rather than a subscription service.

If a second location is not yet available, state that the plan is incomplete; do not pretend one external disk is disaster recovery.

Back up project repositories and uncommitted work; source manifests and metadata; curated raw and derived research data; notebooks, scripts, environment lockfiles, and documentation; local configuration needed to rebuild; and encrypted password-manager export and recovery material, stored separately and securely.

Do not back up caches and rebuildable indexes indiscriminately. Document how to regenerate them.

Use one primary backup tool, run local backups, retain multiple versions, verify checksums, and perform restore drills. A backup that has never been restored is an untested assumption.

**Minimum acceptance:** restore one complete project and one research package into a clean temporary location; compare manifests/checksums; reopen the notebook or workflow; reproduce at least one result.

## 10. Network and offline behavior

- Wired Ethernet is preferred for large downloads and stable operation.
- Wi-Fi is useful but not the primary data-transfer plan.
- Use standard networking and documented drivers.
- Maintain offline copies of critical installers, recovery media, and configuration documentation.
- Research sources may be remote; preserve exact query, retrieval date, and source record.
- Respect API quotas and backoff. Do not hammer archives or scrape sites against their terms.
- Do not assume Internet access is permanent. Core project work, local analysis, notes, and backups must continue offline.

## 11. Human-operability requirements

The workstation is for one person, not a system-administration hobby.

- One documented installation path.
- One recommended package/environment approach.
- One primary backup procedure.
- One primary research directory structure.
- A small number of launchers for common tasks.
- Clear status indicators for storage, backup freshness, GPU availability, and system updates.
- Plain-language error messages and recovery instructions.
- No mandatory terminal knowledge for routine opening, searching, and reviewing research.
- Advanced terminal operations remain available and documented.
- Desktop font/scaling settings must be comfortable at 150% zoom.
- Avoid decorative dashboards, unnecessary daemons, and background agents that add failure modes without demonstrated value.

## 12. Build and deployment sequence

### Phase 0 — Validate design before ordering
1. Confirm current prices and total landed cost.
2. Verify CPU, motherboard, memory QVL, GPU, case, PSU, cooler, and drive compatibility.
3. Verify Linux kernel and GPU driver support for exact hardware.
4. Confirm physical dimensions, PSU connectors, power draw, and UPS capacity.
5. Confirm warranty, return policy, and replacement availability.
6. Freeze a final parts list only after these checks.

### Phase 1 — Assemble and validate hardware
1. Record serial numbers and retain invoices/warranty details.
2. Assemble with safe handling and correct PSU cables.
3. Update firmware using documented methods.
4. Run memory diagnostics and sustained CPU/GPU tests.
5. Check temperatures, fan behavior, storage SMART data, and system logs.
6. Test UPS signaling and clean shutdown.

### Phase 2 — Install operating system
1. Install supported Linux release with disk encryption.
2. Create standard user and administrator separation.
3. Install GPU driver using the distribution's supported route.
4. Apply security updates.
5. Configure firewall, time sync, and backups.
6. Save a clean system inventory and recovery notes.

### Phase 3 — Establish research environment
1. Install Git, Python, uv, Jupyter, and core command-line utilities.
2. Create the directory structure.
3. Set up Zotero or equivalent local reference management.
4. Establish metadata and checksum conventions.
5. Install only the first-tier scientific stack.
6. Validate local GPU compute with a small reproducible test.
7. Add specialized tools only when an investigation requires them.

### Phase 4 — Build the Akasha discovery workflow
1. Search catalogs and repositories before writing crawlers.
2. Create source records and acquisition logs.
3. Acquire one small, openly licensed sample dataset.
4. Verify checksum and citation.
5. Analyze it in a documented notebook or script.
6. Produce a reproducible figure/report.
7. Archive the complete package and restore it from backup.

### Phase 5 — Grow by evidence

Add storage, software, services, or hardware only when a real bottleneck is recorded with the workload that exposes it, measurements or reproducible symptoms, alternatives considered, total cost and maintenance burden, expected benefit, and an acceptance test.

## 13. Acceptance tests: when the machine is ready

The workstation is not ready merely because it boots.

### Hardware and stability
- [ ] Memory test completes without errors.
- [ ] CPU and GPU sustained tests complete without crashes or unexpected thermal problems.
- [ ] Storage health is clean; SMART baseline is recorded.
- [ ] UPS can signal the system and initiate safe shutdown.
- [ ] No unexplained reboots, power faults, or hardware errors during a sustained validation period.

### Operating system and security
- [ ] Linux installation and recovery media are documented.
- [ ] Disk encryption and recovery-key custody are tested.
- [ ] Firewall and update policy are active.
- [ ] Daily account is not an administrator.
- [ ] GPU driver and compute test work on the selected supported stack.
- [ ] No required subscription or cloud credential is needed for core operation.

### Research workflow
- [ ] Python/uv environment can be recreated from a lockfile.
- [ ] A small public dataset can be discovered, acquired, checksum-verified, cited, and analyzed.
- [ ] A notebook or script reproduces a result from a clean environment.
- [ ] Raw source files remain unchanged; derived outputs have provenance.
- [ ] Research package can be found through local search/catalog metadata.

### Recovery
- [ ] A complete project restores to a clean location.
- [ ] A research package restores with matching checksums.
- [ ] At least one analysis can be rerun after restoration.
- [ ] Backup freshness and known gaps are visible.
- [ ] Operator can follow documented recovery without an administrator team.

## 14. Procurement rules and stop conditions

Do not purchase if:
- landed total exceeds $10,000;
- exact GPU driver/kernel compatibility is unknown;
- motherboard memory support is unverified;
- PSU does not meet exact GPU connector and power requirements;
- case cannot fit GPU and cooling arrangement;
- storage capacity has been confused with redundancy;
- a required software feature depends on a subscription;
- vendor return/warranty terms are unclear;
- build requires proprietary software merely to operate ordinary hardware functions.

A prebuilt may be acceptable only if every material component, Linux support, warranty, serviceability, and total cost meet this specification. Do not accept an opaque gaming prebuilt with inadequate RAM, one undersized SSD, weak cooling, or an unknown motherboard/PSU.

## 15. Open decisions intentionally deferred

These are not questions for the operator to solve now. Resolve them from current evidence at procurement time:
- exact CPU SKU and motherboard;
- exact GPU model and current VRAM/value;
- exact RAM kit and ECC behavior;
- exact Linux distribution release and kernel;
- exact NVMe/HDD models and backup media;
- exact UPS model and runtime;
- exact monitor and ergonomic accessories.

The design uses capability classes rather than frozen product names so a future purchase is not trapped by obsolete prices or discontinued hardware.

## 16. Final design principle

**Build one dependable, expandable research workstation for one human operator. Keep it local-first, subscription-free, Linux-native, reproducible, recoverable, and understandable.**

A $10,000 ceiling should buy capability and longevity—not complexity for its own sake. The machine should make discovery easier while remaining a tool Jimmy can actually own, operate, understand, and recover.
