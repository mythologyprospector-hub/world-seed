# Akasha Software — Short Checklist

Companion to [the extended software inventory](AKASHA_SOFTWARE_EXTENDED.md). Verify current support and licensing before installing.

## Foundation
- [ ] Linux OS, firmware, kernel, chipset and supported discrete-GPU drivers
- [ ] Git, GitHub CLI, OpenSSH, build tools, CMake, Ninja, Make
- [ ] curl, wget, aria2, jq, yq, archive utilities
- [ ] Python + uv; R + renv; Julia; C/C++ and Fortran compilers
- [ ] VSCodium/VS Code, JupyterLab, IPython, Quarto, Pandoc
- [ ] Zotero + browser connector; JabRef optional

## Scientific core
- [ ] NumPy, SciPy, pandas, Polars, PyArrow
- [ ] Matplotlib, Plotly, SymPy, statsmodels, scikit-learn
- [ ] DuckDB, SQLite; PostgreSQL/PostGIS when justified
- [ ] xarray, Dask, Zarr, HDF5, NetCDF
- [ ] PyTorch and/or JAX; TensorFlow only if needed
- [ ] R tidyverse, data.table, ggplot2, Bioconductor
- [ ] Pint/units and uncertainty tools

## Data and workflows
- [ ] rclone, fsspec, AWS CLI, Earthaccess, STAC/OPeNDAP/ERDDAP clients
- [ ] DataLad, git-annex, DVC; Git LFS only for suitable assets
- [ ] Snakemake, Nextflow, Make/just
- [ ] Podman or Apptainer; Docker Engine only when required
- [ ] pytest, Ruff, pre-commit, notebook execution tools
- [ ] SHA-256/BLAKE3 checksums, dataset manifests, DOI/citation/provenance records

## Visualization and specialist tools
- [ ] QGIS, GDAL, PROJ, GRASS, GeoPandas, Rasterio
- [ ] ParaView, VisIt, VTK, Blender, Inkscape
- [ ] Fiji/ImageJ, napari, 3D Slicer
- [ ] Astronomy: Astropy, Astroquery, TOPCAT, Aladin, DS9, Stellarium, CASA/WSClean as needed
- [ ] Particle physics: ROOT, Uproot, Awkward, Coffea, Geant4, HEP tools as needed
- [ ] Earth science: CDO, NCO, ecCodes, MetPy, Py-ART, Satpy, ObsPy, PyGMT
- [ ] Bioinformatics: Biopython, BLAST+, HMMER, SAMtools, BCFtools, BEDTools, FastQC/MultiQC, QIIME 2
- [ ] Neuroscience: MNE, Nilearn, NiBabel, BIDS, NWB, DANDI tools
- [ ] Materials/chemistry: ASE, pymatgen, Quantum ESPRESSO, CP2K, LAMMPS, GROMACS, OpenMM, RDKit
- [ ] Engineering: OpenFOAM, FEniCSx, Gmsh, FreeCAD, KiCad, ngspice

## Security and preservation
- [ ] KeePassXC, age/GPG, SOPS where appropriate
- [ ] restic or BorgBackup; Syncthing as sync, not backup
- [ ] rclone and encrypted off-machine backup
- [ ] Firewall, system monitoring, disk/NVMe health tools
- [ ] Test restore; never store credentials or controlled data in public GitHub

## Service accounts and catalogs
- [ ] OpenAlex, Crossref, DataCite, ORCID, Semantic Scholar, Europe PMC, PubMed, arXiv, NASA ADS/SciX
- [ ] Zenodo, Dataverse, OSF, Figshare, Dryad, re3data, FAIRsharing
- [ ] Hugging Face Datasets and Kaggle (license/provenance checks)
- [ ] NASA APIs/Earthdata, Copernicus Data Space, NOAA, USGS
- [ ] CERN Open Data, HEPData, Breakthrough Listen
- [ ] GitHub, Zenodo DOI integration, Software Heritage

## Install discipline
- [ ] Separate locked environments by research domain
- [ ] Install specialist packages when a real dataset/workflow requires them
- [ ] Prefer official sources and signed releases
- [ ] Record version, license, install source, and tested platform
- [ ] Never assume free access means open license or zero cloud/egress cost
