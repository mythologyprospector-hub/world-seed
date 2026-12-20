# Akasha Software and Research Workstation — Extended Inventory

**Status:** Planning inventory. Verify current versions, Linux support, licenses, and hardware requirements before installation.  
**Preference:** Free/open-source software and free public services first.  
**Platform:** Linux-first and portable where practical; exact distribution and hardware are separate decisions.

## How to read this list
- **Core:** foundational tools worth having on the workstation.
- **High value:** install when a research lane becomes active; some are sensible to pre-stage.
- **Specialist:** keep in the catalog and install when a concrete project needs it.
- **Service/account:** configure only when needed; not a desktop installation.
- **Caution:** proprietary, resource-heavy, immature, legacy, or subject to changing terms.

The goal is a ready research environment, not an unmaintainable pile of software. Use isolated environments, reproducible manifests, and project-specific versions rather than installing every library globally.

## 1. Operating system, firmware, and system foundation

### Core
- Supported Linux distribution with security updates; compare Debian Stable, Ubuntu LTS, and Fedora Workstation. Prefer stable repositories and documented hardware support.
- Vendor BIOS/UEFI and firmware update utility; record firmware versions and settings.
- Linux kernel, firmware, chipset, Wi-Fi, Bluetooth, audio, and printer drivers appropriate to the machine.
- Git for version control.
- GitHub CLI for authenticated repository workflows.
- OpenSSH client for secure remote access and Git transport.
- curl, wget, aria2 for network retrieval and resumable large downloads.
- jq and yq for JSON/YAML inspection.
- build-essential or distribution equivalent; GCC/Clang toolchains.
- pkg-config, CMake, Ninja, Meson, Make.
- htop/btop, sysstat, iotop, nvtop where supported.
- smartmontools, nvme-cli, lm-sensors for disk, NVMe, and thermal health.
- fwupd where supported.
- man-db, info, local documentation and help tools.

### Graphics and compute
- Mesa, Vulkan runtime and diagnostic tools.
- Exact vendor-supported GPU driver for the selected card.
- NVIDIA driver and CUDA toolkit only if chosen workloads require NVIDIA; verify the supported driver/toolkit matrix.
- AMDGPU/Mesa and ROCm only for supported AMD models and workloads; ROCm support is not universal.
- Intel oneAPI/GPU compute only if relevant to selected hardware.
- OpenCL components only when a workload requires them.
- clinfo and vulkaninfo to verify actual device capability.
- Avoid installing competing GPU stacks blindly; record the tested driver/runtime combination.

## 2. Languages and environment managers

### Core / high value
- Python 3 as the primary scientific and automation language.
- uv for Python interpreters, environments, dependencies, projects, and lockfiles.
- R for statistics and visualization; renv for reproducible R libraries.
- Julia for numerical/scientific computing; preserve project manifests.
- C and C++ compilers for native scientific libraries.
- Fortran compiler for established numerical, climate, and scientific codes.
- Rust/cargo for robust systems utilities where useful.
- Java/Kotlin, Node.js, and Go when a selected tool or service requires them.

### Environment and package management
- pixi for reproducible multi-language scientific environments.
- Micromamba/Mamba/Conda for compiled scientific packages; choose one consistent approach per project.
- pipx for isolated Python command-line applications.
- direnv for project-local environment settings; never commit secrets.
- Nix as an optional advanced reproducibility system; powerful but adds maintenance overhead.
- Julia Pkg, Cargo, npm/pnpm as language-native managers.
- pre-commit for repeatable quality checks.
- Use lockfiles and separate environments by research domain.

## 3. Editors, notebooks, documentation, and research notes

### Core
- VSCodium or Visual Studio Code; review extension licensing and telemetry settings.
- JupyterLab and IPython for interactive analysis.
- Quarto for reproducible reports, notebooks, books, and websites.
- Pandoc for document conversion.
- Zotero and Zotero Connector for bibliography, PDFs, and citations; free/open source.
- JabRef as an alternative BibTeX manager.
- Markdown notes in Git for durable, searchable research records.
- OpenRefine for cleaning and reconciling messy tabular data.

### Useful additions
- RStudio Desktop / Positron for R and data science; check edition and license.
- Spyder for Python scientific work.
- Neovim or Emacs as optional editor environments.
- Typst and TeX Live/LaTeX for technical typesetting.
- Mermaid and Graphviz for diagrams.
- Inkscape and draw.io desktop for vector figures and diagrams.
- Obsidian is proprietary/free-to-use for personal use; optional only. Keep canonical notes in portable Markdown.

## 4. Core scientific Python and numerical stack

### Core
- NumPy — arrays and numerical foundations.
- SciPy — optimization, integration, signal processing, statistics, and scientific algorithms.
- pandas — tabular data.
- Polars — fast DataFrame processing.
- PyArrow — Arrow and Parquet interoperability.
- DuckDB — analytical SQL over local files and large tabular data.
- Matplotlib — foundational plotting.
- SymPy — symbolic mathematics.
- statsmodels — statistical models and inference.
- scikit-learn — classical machine learning.

### High value
- xarray — labelled multidimensional arrays for climate, ocean, satellite, and simulation data.
- Dask — parallel and out-of-core computing.
- Zarr — chunked, compressed N-dimensional data.
- h5py/HDF5, PyTables — hierarchical scientific data.
- netCDF4/h5netcdf — climate and ocean formats.
- Numba and Cython — accelerate selected Python kernels.
- JAX — accelerated arrays and automatic differentiation.
- PyTorch — deep learning and scientific ML.
- TensorFlow/Keras — alternative ML stack; install only when required.
- PyMC, ArviZ, Stan/CmdStanPy — Bayesian modeling and diagnostics.
- NetworkX and igraph — graph analysis.
- Pint and uncertainties — units, dimensional checks, and uncertainty propagation.
- Astropy units/quantities for astronomy.

### R ecosystem
- tidyverse, data.table, ggplot2.
- Bioconductor for biological data.
- sf and terra for spatial data.
- targets for reproducible pipelines.
- renv for package lockfiles.
- Quarto / R Markdown for reporting.

## 5. Mathematics and computer algebra
- SageMath — broad open-source mathematics environment.
- GNU Octave — MATLAB-like numerical computing.
- Maxima — symbolic algebra.
- GAP — computational discrete algebra.
- PARI/GP — number theory.
- Singular — computer algebra and algebraic geometry.
- Macaulay2 — algebraic geometry and commutative algebra.
- Lean 4 — proof assistant and formal mathematics.
- These tools are not interchangeable; choose by mathematical task.

## 6. Data formats, databases, and storage

### Formats to recognize
- CSV/TSV, JSON/JSONL, XML.
- Parquet and Apache Arrow for columnar data.
- HDF5, NetCDF/CF, Zarr for scientific arrays.
- FITS and ASDF for astronomy.
- ROOT for high-energy physics.
- MiniSEED and StationXML for seismology.
- SEG-Y for seismic reflection data.
- GeoTIFF/Cloud Optimized GeoTIFF, GeoPackage, FlatGeobuf, Shapefile, LAS/LAZ for geospatial data.
- FASTA, FASTQ, BAM, CRAM, SAM, VCF, BED, GFF/GTF for genomics.
- mzML and mzTab for mass spectrometry.
- DICOM and NIfTI for medical imaging; apply privacy controls.
- BIDS and NWB for neuroscience.

### Databases
- SQLite — embedded indexes, manifests, and small research catalogs.
- DuckDB — local analytical SQL over CSV, Parquet, JSON, and more.
- PostgreSQL — durable relational store.
- PostGIS — geospatial PostgreSQL extension.
- TimescaleDB — optional time-series extension; check current licensing and distribution.
- Redis — optional cache/queue, not a scientific archive.
- OpenSearch — optional full-text/search infrastructure when simpler indexes are insufficient.
- MinIO or another S3-compatible object store — optional; verify current license and project status.
- Apache Iceberg / Delta Lake — advanced lakehouse formats; defer until scale and concurrency justify them.

## 7. Data acquisition, transfer, cataloging, and provenance

### Core
- curl, wget, aria2 for direct/resumable retrieval.
- rclone for transfer and synchronization.
- fsspec for Python filesystem access across local, HTTP, S3, and other stores.
- AWS CLI, s3cmd, Google Cloud CLI, Azure CLI only when required.
- earthaccess for NASA Earthdata/CMR and cloud-hosted Earth science data.
- intake for catalog-driven dataset discovery/loading.
- pystac and pystac-client for geospatial/STAC catalogs.
- OPeNDAP, THREDDS, and ERDDAP clients for remote scientific data.
- requests/httpx for APIs; Bruno for API exploration.
- jq for API responses.
- sha256sum or b3sum for integrity checks.
- file, unzip, 7z, tar, zstd, pigz for archives.

### Provenance and data versioning
- DataLad and git-annex for versioned distributed data workflows.
- DVC for data/model artifacts and pipelines.
- Git LFS for selected binary assets, not a general scientific archive.
- Frictionless Data for tabular dataset descriptions and validation.
- RO-Crate for research-object provenance.
- BagIt for package validation.
- DataCite metadata, DCAT/DCAT-US, Schema.org Dataset, STAC.
- FAIR principles: findable, accessible, interoperable, reusable.
- Maintain a dataset manifest: source, DOI/accession, creator, publisher, license, retrieval date, version, query, file list, sizes, checksums, format, units, coordinate system, processing history, and caveats.

## 8. Workflow engines, reproducibility, and automation
- Snakemake — readable reproducible scientific workflows.
- Nextflow — portable data-intensive pipelines, especially genomics/HPC.
- GNU Make and just — simple task/dependency runners.
- GitHub Actions — CI for code, tests, docs, and small scheduled jobs; not a data warehouse or HPC scheduler.
- MLflow — experiment and artifact tracking.
- TensorBoard — inspect training runs.
- Papermill, nbclient, nbconvert — parameterize/execute notebooks.
- pytest and Hypothesis — tests and property-based tests.
- Ruff, Black, mypy, pyright — Python quality tools; choose a consistent subset.
- tox/Nox — test environments.
- Podman — daemonless containers.
- Apptainer — portable containers common on HPC.
- Docker Engine — widely supported; distinguish Engine from Docker Desktop licensing.
- KVM/QEMU and virt-manager — local virtual machines.
- Slurm client tools — connect to a Slurm cluster if access is granted.
- Globus Connect Personal — optional large research-data transfer; endpoint eligibility and terms vary.

Reproducibility rules: pin versions, preserve lockfiles, keep raw data immutable, record random seeds/parameters/software/hardware, separate exploratory notebooks from tested pipelines, and test small samples before bulk transfer. Containers alone do not guarantee reproducibility.

## 9. Visualization, mapping, and scientific inspection

### General
- Matplotlib, Plotly, Bokeh, Altair, ggplot2.
- ParaView, VisIt, VTK for scientific visualization.
- Gnuplot for reproducible figures.
- Blender for 3D visualization/modeling; not an analysis engine by itself.
- Inkscape, Graphviz for figures and diagrams.

### GIS and Earth observation
- QGIS, GDAL/OGR, PROJ, GRASS GIS.
- SAGA GIS for terrain/spatial analysis; check current maintenance and packaging.
- GeoPandas, Shapely, Rasterio, Fiona, PyProj, Cartopy, rioxarray.
- PDAL and CloudCompare for point clouds.
- CesiumJS for globe visualization; distinguish open-source client from hosted services.
- NASA WorldWind as an alternative virtual globe; evaluate current project status.

### Imaging
- Fiji/ImageJ for scientific image processing and microscopy.
- napari for multidimensional image viewing and plugins.
- 3D Slicer for medical imaging; privacy matters.
- ITK/SimpleITK for image processing.
- OpenSlide for whole-slide pathology images.
- CellProfiler and QuPath for biological/pathology images; verify current license and platform.

## 10. Astronomy, astrophysics, and SETI
- Astropy — core Python astronomy.
- Astroquery — query astronomy archives/catalogs.
- SunPy — solar physics.
- Gammapy — gamma-ray astronomy.
- Lightkurve — Kepler/TESS light curves.
- Skyfield — astronomical positions and time.
- CASA — radio astronomy calibration/imaging; confirm license, platform, and distribution.
- WSClean — radio interferometric imaging.
- CARTA — astronomical image visualization.
- SAOImage DS9 — astronomy image viewer.
- TOPCAT — astronomical tables.
- Aladin Desktop — sky atlas/catalog visualization.
- Stellarium — planetarium and sky visualization.
- HEASoft — NASA high-energy astrophysics software; follow platform instructions.
- IRAF — legacy reduction environment, only for datasets requiring it.
- AIPS — radio astronomy software; review distribution and license.
- PRESTO and SIGPROC — pulsar/radio signal processing.
- IVOA tools/standards — TAP, ADQL, VOTable, SAMP, Virtual Observatory.
- SETI/Breakthrough Listen archive tools — follow archive docs for voltage/filterbank formats and large-file handling.

## 11. Particle physics and high-energy physics
- ROOT — CERN C++ analysis framework and file ecosystem.
- Uproot — read ROOT files from Python.
- Awkward Array — nested/jagged event data.
- Coffea, Vector, Hist, mplhep — columnar HEP analysis and plots.
- Scikit-HEP ecosystem — Python particle-physics tools.
- Geant4 — particle-matter simulation.
- Pythia — event generation.
- MadGraph5_aMC@NLO — matrix-element generation.
- Delphes — fast detector simulation.
- Rivet — analysis preservation/validation.
- pyhf — statistical model fitting/inference.
- HEPData tools and Phoenix/event displays where supported.
- Use experiment-specific environments and containers for exact releases. Older open-data releases may need legacy software and may not run with current releases.

## 12. Geoscience, climate, ocean, and atmospheric science
- xarray, Dask, Zarr, NetCDF, HDF5.
- CDO (Climate Data Operators), NCO (NetCDF Operators).
- ecCodes and cfgrib for GRIB weather data.
- MetPy for meteorological calculations/plots.
- wrf-python for WRF output.
- Py-ART for weather radar.
- Satpy for satellite processing.
- tobac for cloud/feature tracking.
- ObsPy for seismology.
- PyGMT/GMT for geoscientific mapping.
- GemGIS and GemPy for geology.
- QGIS, GDAL, PDAL for geospatial processing.
- Panoply as a scientific data viewer; verify current licensing/platform.

## 13. Biology, genomics, ecology, and neuroscience

### Genomics/bioinformatics
- Biopython.
- NCBI BLAST+ and HMMER.
- SAMtools, BCFtools, BEDTools.
- minimap2, BWA, STAR, HISAT2.
- FastQC, MultiQC, Cutadapt, fastp.
- DESeq2 and edgeR (R/Bioconductor).
- Scanpy/AnnData and Seurat for single-cell data.
- QIIME 2 and mothur for microbiomes.
- Nextflow/Snakemake for reproducible pipelines.
- Galaxy for web-based workflows; public and local instances differ in compute/privacy.

### Structural biology and chemistry
- RDKit for cheminformatics.
- Open Babel for chemical format conversion.
- Avogadro for molecular editing/visualization.
- PyMOL, VMD, ChimeraX for molecular visualization; check edition and license terms.
- MDAnalysis for molecular dynamics trajectories.
- AlphaFold DB is a data resource; model software/weights have separate terms and compute requirements.

### Neuroscience
- MNE-Python for EEG/MEG.
- Nilearn and NiBabel for neuroimaging.
- BIDS tools/validators.
- DANDI tools and NWB for neurophysiology data.
- Open Ephys tools for electrophysiology; device/data terms vary.

## 14. Chemistry, materials, molecular dynamics, engineering
- ASE and pymatgen for atomistic/materials workflows.
- Quantum ESPRESSO and CP2K for electronic structure.
- LAMMPS, GROMACS, OpenMM, HOOMD-blue for molecular/particle simulation.
- OVITO and MDAnalysis for simulation visualization/analysis; check edition/license.
- FEniCSx for finite elements.
- MOOSE Framework for multiphysics; specialist.
- OpenFOAM for computational fluid dynamics; verify the exact distribution and license.
- Elmer FEM, Gmsh, CalculiX for simulation/meshing.
- FreeCAD for parametric CAD.
- KiCad for electronic design.
- ngspice for circuit simulation.
- OpenModelica for equation-based modeling.

## 15. Literature discovery and communication
- OpenAlex, Crossref, DataCite, ORCID.
- Semantic Scholar, Europe PMC, PubMed, PubMed Central.
- arXiv, NASA ADS/SciX, CORE, OpenAIRE, Unpaywall, DOAJ.
- NTRS and OSTI for technical reports.
- Zotero, Zotero Connector, Better BibTeX, JabRef.
- CSL citation styles, Quarto, Pandoc, LaTeX, Typst.
- Zenodo GitHub integration for DOI releases.
- Software Heritage for source-code preservation.
- Google Scholar is useful discovery, not a bulk-data API.

## 16. Security, privacy, backup, and reliability

### Core
- KeePassXC for local password storage.
- age and/or GPG for encryption/signing.
- SOPS for encrypted configuration where appropriate.
- restic or BorgBackup for encrypted deduplicated backups; choose one and test restores.
- rclone for approved remote transfer; use encryption where appropriate.
- Syncthing for peer-to-peer synchronization; sync is not backup.
- UFW or distribution firewall.
- smartmontools, nvme-cli, lm-sensors, system monitoring.
- Lynis for local security auditing; ClamAV as optional scanning, not a complete security strategy.

### Research safety
- Separate public, licensed, controlled-access, and personal data.
- Never place tokens, passwords, SSH private keys, or recovery codes in Git.
- Do not sync controlled-access or human-subject data to unapproved cloud services.
- Encrypt sensitive holdings and backups.
- Verify backups by restoring samples.
- Keep raw source data read-only and preserve original metadata.
- Treat downloaded scripts, notebooks, containers, and archives as untrusted until inspected.

## 17. Services and hosted platforms (not necessarily software)
- GitHub for code, issues, project records, manifests, and small examples; not bulk scientific storage.
- Zenodo for DOI-backed research outputs; check file/storage limits.
- Hugging Face Hub for datasets/models; inspect dataset cards and licenses.
- Kaggle for datasets/competitions; terms are record-specific.
- Google Dataset Search for discovery, not authoritative hosting.
- re3data and FAIRsharing for repository/standard discovery.
- NASA APIs, Earthdata Login, Copernicus Data Space.
- Microsoft Planetary Computer, AWS Registry of Open Data, Google Cloud public datasets; public data can still incur compute/egress costs.
- Pangeo for scalable geoscience tools/community.
- Binder/JupyterHub, Colab, Kaggle Notebooks for optional hosted compute; free resources are limited/ephemeral and some services are proprietary.
- Globus for research-data transfer; eligibility varies.

## 18. Installation strategy

### Install early
1. Supported Linux OS, firmware, chipset/GPU drivers, build tools.
2. Git, GitHub CLI, OpenSSH, curl/wget/aria2, jq/yq, archive tools.
3. Python + uv, R, JupyterLab, Quarto, editor.
4. NumPy, SciPy, pandas, Polars, Matplotlib, SymPy, scikit-learn, DuckDB, PyArrow, xarray.
5. Zotero, OpenRefine, QGIS, Fiji/ImageJ, ParaView.
6. Podman or Apptainer.
7. Backup/encryption tools; test restore before collecting valuable data.

### Catalog now, install on demand
- Maintain records for software name, purpose, official source, license, platform support, install method, tested version, dependencies, and status.
- Keep separate locked environments for astronomy, HEP, climate, GIS, bioinformatics, molecular simulation, and ML.
- Install specialist packages when a concrete dataset/workflow requires them.
- Prefer official packages, signed releases, Conda-forge, PyPI, CRAN, Bioconductor, and project-maintained containers.
- Avoid one enormous global environment.
- For legacy datasets, preserve exact historical software environments in containers/VMs when licenses permit.

## 19. What not to assume
- Free download does not mean public-domain data.
- Open source does not mean actively maintained, secure, or supported on every platform.
- A GPU is not required for most initial research; remote compute can supplement local work.
- An API key is not permission to access controlled data.
- Online presence does not prove data quality, completeness, calibration, or suitability.
- Simulation and synthetic data are not observations; label them distinctly.
- Do not buy proprietary software or cloud capacity before identifying a need and comparing open alternatives.

## 20. Official starting points
- Debian: https://www.debian.org/ ; Ubuntu: https://ubuntu.com/ ; Fedora: https://fedoraproject.org/
- Python: https://www.python.org/ ; uv: https://docs.astral.sh/uv/ ; R: https://www.r-project.org/ ; Julia: https://julialang.org/
- Jupyter: https://jupyter.org/ ; Quarto: https://quarto.org/ ; Zotero: https://www.zotero.org/
- QGIS: https://qgis.org/ ; GDAL: https://gdal.org/ ; ROOT: https://root.cern/ ; Geant4: https://geant4.web.cern.ch/
- Astropy: https://www.astropy.org/ ; CASA: https://casa.nrao.edu/ ; ObsPy: https://www.obspy.org/
- Bioconductor: https://www.bioconductor.org/ ; Snakemake: https://snakemake.github.io/ ; Nextflow: https://www.nextflow.io/
- DuckDB: https://duckdb.org/ ; PostgreSQL: https://www.postgresql.org/ ; DataLad: https://www.datalad.org/ ; DVC: https://dvc.org/
- Apptainer: https://apptainer.org/ ; Podman: https://podman.io/ ; ParaView: https://www.paraview.org/ ; Fiji: https://fiji.sc/
- LAMMPS: https://www.lammps.org/ ; GROMACS: https://www.gromacs.org/ ; OpenMM: https://openmm.org/
- FreeCAD: https://www.freecad.org/ ; KiCad: https://www.kicad.org/ ; KeePassXC: https://keepassxc.org/
- restic: https://restic.net/ ; BorgBackup: https://www.borgbackup.org/ ; Syncthing: https://syncthing.net/
