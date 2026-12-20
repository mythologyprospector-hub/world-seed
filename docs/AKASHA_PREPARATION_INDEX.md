# Akasha Research Preparation

**Purpose:** Prepare a future research workstation and the Akasha/World Seed research practice to discover, obtain, preserve, inspect, analyze, and reproduce real-world evidence across disciplines.

## The eight inventory documents
1. [Software — extended inventory](AKASHA_SOFTWARE_EXTENDED.md)
2. [Software — short checklist](AKASHA_SOFTWARE_SHORT.md)
3. [Scientific data — extended inventory](AKASHA_DATA_EXTENDED.md)
4. [Scientific data — short checklist](AKASHA_DATA_SHORT.md)
5. [Libraries, archives, texts, and software ecosystems — extended inventory](AKASHA_LIBRARIES_EXTENDED.md)
6. [Libraries — short checklist](AKASHA_LIBRARIES_SHORT.md)
7. [Discovery workstation — extended architecture and build specification](AKASHA_DISCOVERY_MACHINE_EXTENDED.md)
8. [Discovery workstation — short build checklist](AKASHA_DISCOVERY_MACHINE_SHORT.md)

## Authorized execution boundary
- The owner has authorized Akasha preparation and implementation as a bounded exception to the World Seed factory freeze. See [Akasha scope and execution charter](AKASHA_SCOPE_AND_EXECUTION_CHARTER.md).
- The World Seed factory acceptance trial remains unchanged and continues independently.
- Substantial Akasha implementation belongs in a dedicated project boundary, not as a runtime subsystem inside the factory.

## Workstation design boundary
- The workstation specification is a planning baseline, not a purchase authorization. Its hard total ceiling is US $10,000 landed cost, with no subscriptions or required paid cloud services.
- Hardware models, prices, Linux release, firmware, drivers, and compatibility must be rechecked at procurement time. The design uses capability classes rather than permanently freezing product SKUs.
- The machine is for one operator. Avoid multi-GPU, server, cluster, or elaborate service architecture until measured workloads justify them.

## Operating principles
- Prefer free access and free/open-source software; do not assume a free-to-read service is open source or that open-source software makes its data open.
- Prefer original custodians, instrument archives, government agencies, research repositories, and documented APIs over scraped copies or anonymous mirrors.
- Search existing archives before building crawlers or replacement infrastructure.
- A catalog record may only be metadata; follow it to the authoritative host and verify the files can actually be obtained.
- Preserve source, citation, license, version, retrieval date, query parameters, processing history, checksums, and limitations with every retained dataset.
- Keep credentials and API tokens out of GitHub. Use approved local secret storage.
- Respect embargoes, human-subject protections, privacy, controlled-access requirements, rate limits, terms, licenses, and attribution.
- Never bypass a paywall, access control, embargo, or data-use agreement. Seek legitimate access or an open alternative.
- Verify current status, formats, APIs, quotas, license terms, and compatibility before relying on any entry.

## Important distinction
The future workstation is not expected to store the world's data. It should discover remote holdings, inspect metadata, request or stream subsets, download selected research packages, and maintain reproducible local working sets. Large archives may require remote analysis, cloud/HPC resources, or collaboration.

## Hardware and capacity notes
- Prefer a Linux-capable workstation with strong CPU performance, ample RAM, fast NVMe storage, expansion options, and a supported discrete GPU if workloads justify it.
- Avoid designing the research stack around one GPU vendor. GPU acceleration is optional for many scientific tasks; CPU-first workflows and remote compute should remain viable.
- Plan storage in tiers: fast working storage, larger local archive storage, and independent backup.
- Confirm exact GPU, driver, CUDA/ROCm support, RAM, storage, power, cooling, and Linux compatibility before buying.
- Do not download a dataset merely because it exists. Record expected size, value, license, and sampling plan first.

This inventory is broad by design. It is a living map, not a claim that every source has unrestricted data, every API is free of registration, or every program works on every Linux distribution.
