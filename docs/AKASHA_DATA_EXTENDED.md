# Scientific Data Acquisition and Access — Extended Inventory

**Status:** Research-source inventory. Check each dataset's current access policy, license, and technical documentation at acquisition time.  
**Goal:** Establish lawful, reproducible routes to real observations, experimental results, measurements, simulations, and research records across disciplines.

## 1. Acquisition philosophy

For every candidate source, determine:
1. Who created and curates the data?
2. Is this the original custodian, a mirror, or a catalog pointing elsewhere?
3. What is available: metadata, paper tables, processed data, raw observations, telemetry, simulation, or derived product?
4. What license and reuse rights apply? Is attribution or DOI citation required?
5. Is access open, account-gated, API-key gated, embargoed, proposal-based, institution-restricted, or controlled?
6. Are there download/query limits, storage costs, compute/egress charges, or data-use agreements?
7. What formats, units, coordinate systems, calibration files, and documentation are required?
8. How will completeness, provenance, integrity, uncertainty, and reproducibility be verified?

A dataset can be free to download but not open-licensed. A catalog may contain metadata while files live elsewhere. A paper's plot may be readable while underlying event-level data are not. A simulation is not a measurement. Label these distinctions.

## 2. General discovery and repositories

### High-priority starting points
- [Zenodo](https://zenodo.org/) — CERN/OpenAIRE-supported repository for datasets, software, papers, and other research outputs; DOI-backed. API: https://developers.zenodo.org/
- [Harvard Dataverse](https://dataverse.harvard.edu/) — multidisciplinary repository; search, inspect, download, cite, and use APIs. API: https://guides.dataverse.org/en/latest/api/
- [Dataverse](https://dataverse.org/) — open-source repository platform used by many institutions.
- [Open Science Framework](https://osf.io/) — project files, registrations, preprints, and APIs; project access varies.
- [Figshare](https://figshare.com/) — datasets and research outputs; API and record terms apply.
- [Dryad](https://datadryad.org/) — research datasets, often linked to publications; deposit fees may apply even where public access is free.
- [Mendeley Data](https://data.mendeley.com/) — multidisciplinary datasets and API; terms vary.
- [re3data](https://www.re3data.org/) — registry of research repositories; use it to find discipline-specific archives.
- [FAIRsharing](https://fairsharing.org/) — data standards, databases, and policies.
- [OpenAIRE Explore](https://explore.openaire.eu/) — research outputs, projects, organizations, datasets.
- [DataCite Commons](https://commons.datacite.org/) — DOI-linked research objects and metadata.
- [Google Dataset Search](https://datasetsearch.research.google.com/) — discovery index only; follow records to original hosts.
- [Kaggle Datasets](https://www.kaggle.com/datasets) — useful discovery/hosted files; inspect each license, origin, terms, and competition rules.
- [Hugging Face Datasets](https://huggingface.co/datasets) — dataset cards, versioning, and tooling; inspect provenance, license, and gated access.
- [GitHub](https://github.com/) — code, small examples, manifests, analysis; not bulk scientific-data storage.
- [Software Heritage](https://www.softwareheritage.org/) — source-code preservation, not a general dataset archive.
- [Internet Archive](https://archive.org/) — digitized books, media, software, collections; rights/access vary.
- [Open Data Inception](https://opendatainception.io/) — directory of open-data portals; discovery aid, not source of record.

### Literature and scholarly metadata
- [OpenAlex](https://openalex.org/) — open scholarly works, authors, institutions, topics, citations, API: https://docs.openalex.org/
- [Crossref](https://www.crossref.org/) — DOI/publication metadata API: https://api.crossref.org/
- [DataCite](https://datacite.org/) — dataset/software DOI metadata and API.
- [ORCID](https://orcid.org/) — researcher identifiers and public API; profile visibility is user-controlled.
- [Semantic Scholar](https://www.semanticscholar.org/) — literature search/API; terms and rate limits apply.
- [Europe PMC](https://europepmc.org/) — biomedical publications, full text where available, grants, APIs.
- [PubMed](https://pubmed.ncbi.nlm.nih.gov/) — biomedical citations/abstracts; not all articles are open full text.
- [PubMed Central](https://pmc.ncbi.nlm.nih.gov/) — full-text archive for open-access/deposited articles.
- [arXiv](https://arxiv.org/) — physics, mathematics, computing, statistics, quantitative biology and more; preprints are not automatically peer-reviewed.
- [NASA ADS/SciX](https://ui.adsabs.harvard.edu/) — astronomy/physics literature and data/software links.
- [CORE](https://core.ac.uk/), [OpenAIRE](https://www.openaire.eu/), [Unpaywall](https://unpaywall.org/), [DOAJ](https://doaj.org/) — open-access discovery.
- [NTRS](https://ntrs.nasa.gov/) — NASA technical reports and historical technical records.
- [OSTI.GOV](https://www.osti.gov/) — U.S. DOE scientific/technical information, publications, datasets, software, APIs.
- [Science.gov](https://www.science.gov/) — U.S. federal science discovery.

## 3. Particle physics, LHC, and high-energy physics

### Archives
- [CERN Open Data Portal](https://opendata.cern.ch/) — preserved research outputs from CERN experiments, including datasets, software, virtual environments, and documentation. Covers ATLAS, CMS, ALICE, LHCb, and legacy experiments. Data levels differ: simplified educational/research formats, reconstructed analysis data, and limited raw-level releases. Docs: https://opendata.cern.ch/docs/about
- [ATLAS Open Data](https://opendata.atlas.cern/) — collision data, simulated events, browser analysis, notebooks, event displays, and tutorials. Start with educational datasets before full research releases.
- [CMS Open Data](https://opendata.cern.ch/docs/about-cms) — CMS datasets and experiment-specific software. Historical releases may require older software.
- [ALICE Open Data](https://opendata.cern.ch/docs/about-alice) — heavy-ion and particle-physics data and tutorials; verify releases.
- [LHCb Open Data](https://opendata.cern.ch/docs/about-lhcb) — released data and analysis guidance.
- [HEPData](https://www.hepdata.net/) — machine-readable tables and numerical data from high-energy physics publications; often the easiest entry before event-level analysis.
- [INSPIRE-HEP](https://inspirehep.net/) — high-energy physics literature, authors, institutions, citations.
- [Particle Data Group](https://pdg.lbl.gov/) — reviewed particle properties, constants, summaries, reference data.
- [CERN Repository](https://repository.cern/) — reports, papers, records, and selected datasets.
- [Fermilab](https://www.fnal.gov/) and [DESY](https://www.desy.de/) — experiment-specific releases and research records; inspect each collaboration's policy.

### Legitimate request routes
- Read the experiment's data-preservation and access policy first.
- Contact experiment open-data or preservation support; CERN guidance: https://openscience.cern/research-data-management-open-data/
- Ask whether the required level, run period, calibration, simulation, or software is scheduled for release.
- HEPData publication-data submission is coordinated through the relevant experiment/collaboration; an outsider cannot upload another collaboration's unpublished data.
- New detector data or collaboration-level research may require institutional affiliation, collaboration membership, a proposal, or approved partnership.
- Public open data does not grant access to live detector systems or unreleased raw data.
- Cite dataset DOI and related paper; preserve exact software release and analysis configuration.

## 4. Astronomy, astrophysics, gravitational waves, and SETI

### Astronomy archives and catalogs
- [ESA Gaia Archive](https://gea.esac.esa.int/archive/) — astrometry, photometry, radial velocities, catalogs, ADQL/TAP.
- [ESA Science Archives](https://www.cosmos.esa.int/web/esdc) — mission-specific archives.
- [ESO Science Archive](https://archive.eso.org/) — raw and processed telescope observations, images, spectra, catalogs, metadata.
- [ALMA Science Archive](https://almascience.nrao.edu/) — millimeter/submillimeter radio observations.
- [NRAO Science Data Archive](https://data.nrao.edu/) — radio telescope observations; check proprietary period and release status.
- [NOIRLab Astro Data Lab](https://datalab.noirlab.edu/) — survey catalogs and query services.
- [Sloan Digital Sky Survey](https://www.sdss.org/) — imaging, spectra, catalogs, data releases, SQL.
- [MAST](https://mast.stsci.edu/) — Hubble, JWST, TESS, Kepler, and other mission data.
- [HEASARC](https://heasarc.gsfc.nasa.gov/) — high-energy astrophysics archives/catalogs.
- [NASA/IPAC IRSA](https://irsa.ipac.caltech.edu/) — infrared and survey data.
- [Chandra Data Archive](https://cxc.cfa.harvard.edu/cda/) — X-ray observations.
- [XMM-Newton Science Archive](https://www.cosmos.esa.int/web/xmm-newton/xsa) — X-ray mission archive.
- [Fermi Science Support Center](https://fermi.gsfc.nasa.gov/ssc/) — gamma-ray data, tools, catalogs.
- [Swift Science Data Center](https://www.swift.ac.uk/) — mission products and tools.
- [NASA Planetary Data System](https://pds.nasa.gov/) — planetary mission data and documentation.
- [NASA Exoplanet Archive](https://exoplanetarchive.ipac.caltech.edu/) — exoplanet catalogs, stellar data, light curves, APIs.
- [VizieR](https://vizier.cds.unistra.fr/), [SIMBAD](https://simbad.cds.unistra.fr/), [NED](https://ned.ipac.caltech.edu/), [SkyView](https://skyview.gsfc.nasa.gov/) — catalogs, object identities, extragalactic data, sky imagery.
- [Canadian Astronomy Data Centre](https://www.cadc-ccda.hia-iha.nrc-cnrc.gc.ca/) — archives and VO services.
- [IVOA](https://www.ivoa.net/) — interoperability standards: TAP, ADQL, VOTable, SAMP, VO protocols.

### SETI and radio astronomy
- [Breakthrough Listen Open Data](https://seti.berkeley.edu/opendata) — public radio observations and data products. Large files and specialist formats are common; read docs before bulk downloads.
- [Berkeley SETI Research Center](https://seti.berkeley.edu/) — project information, papers, tools, education.
- [SETI Institute](https://www.seti.org/) — research programs, publications, public participation, data releases.
- [SETI@home](https://setiathome.berkeley.edu/) — historical distributed-computing project; check current status before planning participation.
- [NRAO Archive](https://data.nrao.edu/) — radio telescope observations, some released after proprietary periods.
- [LOFAR Long Term Archive](https://lta.lofar.eu/) — low-frequency radio astronomy data; account/access rules vary.
- [SARAO/MeerKAT](https://www.sarao.ac.za/) and [Murchison Widefield Array](https://www.mwatelescope.org/) — radio astronomy projects and data releases; check archive rules.
- [ATNF Pulsar Research](https://www.atnf.csiro.au/research/pulsar/) — pulsar research resources.

### Gravitational waves and multi-messenger
- [Gravitational Wave Open Science Center (GWOSC)](https://gwosc.org/) — public LIGO/Virgo/KAGRA strain data, event catalogs, tutorials, APIs.
- [IceCube data releases](https://icecube.wisc.edu/data-releases/) — public neutrino samples; not all collaboration data are public.
- [KM3NeT](https://www.km3net.org/) — neutrino observatory publications/releases; check current data availability.
- [Astro-COLIBRI](https://astro-colibri.science/) — multi-messenger alerts and transient discovery.
- [NASA GCN](https://gcn.nasa.gov/) — transient alerts/notices; distinguish public notices from restricted follow-up data.

### Request/proposal routes
- Search by target, coordinates, instrument, proposal ID, and date.
- For proprietary observations, use documented archive request or observing-proposal processes.
- Telescope time is generally obtained through periodic observing proposals, not arbitrary live instrument access.
- Contact archive helpdesks with science question, target, instrument, date range, required data level, and intended use.
- Ask SETI archive maintainers about release schedules, formats, metadata, quality flags, and small test subsets.
- Preserve observation metadata and instrument configuration; raw radio bytes are not interpretable by themselves.

## 5. NOAA, climate, weather, oceans, and Earth observation

### NOAA and ocean/atmosphere
- [NOAA NCEI](https://www.ncei.noaa.gov/) — climate, weather, ocean, geophysical, environmental archives.
- [NCEI Web Services](https://www.ncei.noaa.gov/support/access-data-service-api-user-documentation) — APIs and services; some require tokens.
- [Climate Data Online](https://www.ncei.noaa.gov/cdo-web/) — station observations and climate summaries.
- [NOAA Open Data Dissemination](https://www.noaa.gov/information-technology/open-data-dissemination) and [Big Data Program](https://www.noaa.gov/big-data-program) — cloud-hosted public datasets; compute/egress may still cost money.
- [NOAA Physical Sciences Laboratory](https://psl.noaa.gov/data/) — atmospheric/climate datasets.
- [NEXRAD](https://www.ncei.noaa.gov/products/radar/next-generation-weather-radar) — weather radar data.
- [National Data Buoy Center](https://www.ndbc.noaa.gov/) — buoy observations and marine weather.
- [NOAA CoastWatch](https://coastwatch.noaa.gov/) — ocean/coastal satellite data.
- [Coral Reef Watch](https://coralreefwatch.noaa.gov/) — coral reef and ocean heat stress products.
- [NOAA CLASS](https://www.class.noaa.gov/) — satellite archive; account/ordering rules may apply.
- [NOMADS](https://nomads.ncep.noaa.gov/) — model and forecast data.
- [ERDDAP](https://coastwatch.pfeg.noaa.gov/erddap/) — discover/query gridded and tabular environmental data.
- [IOOS](https://ioos.noaa.gov/) — U.S. coastal/ocean observing networks.
- [Argo](https://argo.ucsd.edu/) — global ocean profiling float observations.
- [Global Drifter Program](https://www.aoml.noaa.gov/phod/gdp/) — ocean surface drifter observations.

### NASA and satellite Earth observation
- [NASA Earthdata](https://www.earthdata.nasa.gov/) — Earth observation data; free Earthdata Login required for many downloads.
- [Earthdata Search](https://search.earthdata.nasa.gov/) and [CMR](https://cmr.earthdata.nasa.gov/) — dataset discovery and metadata APIs.
- [NASA Earthdata Cloud](https://www.earthdata.nasa.gov/about/esdis/esco/cloud-evolution) — cloud-hosted Earth science data.
- [NASA Science Data Portal](https://science.data.nasa.gov/) — astrophysics, Earth, heliophysics, planetary, biological/physical science repositories.
- [NASA Open Data](https://data.nasa.gov/) — dataset metadata catalog; many records link to separate authoritative archives.
- [NASA GIBS](https://www.earthdata.nasa.gov/eosdis/science-system-description/eosdis-components/gibs) — imagery visualization services.
- [NASA FIRMS](https://firms.modaps.eosdis.nasa.gov/) — active-fire data and APIs.
- [NASA Giovanni](https://giovanni.gsfc.nasa.gov/giovanni/) — web-based Earth science analysis/visualization.
- [Copernicus Data Space](https://dataspace.copernicus.eu/) — Sentinel data and APIs.
- [Copernicus Climate Data Store](https://cds.climate.copernicus.eu/) — climate and reanalysis; registration/license terms apply.
- [Copernicus Marine](https://marine.copernicus.eu/) — ocean observations, models, products.
- [ESA Earth Online](https://earth.esa.int/eogateway) — Earth observation missions/data.
- [USGS EarthExplorer](https://earthexplorer.usgs.gov/) and [Landsat](https://www.usgs.gov/landsat-missions) — imagery, elevation, mission data.
- [Microsoft Planetary Computer](https://planetarycomputer.microsoft.com/) — STAC/cloud geospatial data; review service terms/costs.
- [Pangeo](https://pangeo.io/) — open-source scalable geoscience ecosystem.

### Access notes
- Prefer APIs, STAC, OPeNDAP, ERDDAP, and cloud-native chunks to avoid unnecessary full-archive downloads.
- Useful clients: earthaccess, pystac-client, xarray, fsspec, rioxarray, Satpy, cfgrib.
- Public cloud buckets can still incur compute, request, or egress charges.
- Ask NOAA/NASA helpdesks with dataset, station/mission, date range, region, format, and research purpose.
- Some APIs require free registration or keys; keep them local and respect quotas.

## 6. Geology, earthquakes, water, ecology, biodiversity
- [USGS Science Data Catalog](https://data.usgs.gov/datacatalog/) — USGS datasets/metadata.
- [USGS Earthquake API](https://earthquake.usgs.gov/fdsnws/event/1/) — event search and GeoJSON/CSV/XML.
- [USGS National Map](https://www.usgs.gov/programs/national-geospatial-program/national-map) and [3DEP](https://www.usgs.gov/3d-elevation-program) — elevation, hydrography, lidar.
- [USGS Water Data APIs](https://api.waterdata.usgs.gov/) and [NWIS](https://waterdata.usgs.gov/nwis) — streamflow, groundwater, water quality; check current API migration docs.
- [EarthScope Consortium](https://www.earthscope.org/) and [data services](https://www.earthscope.org/data/) — seismic/geodetic/geophysical data, including successor systems to legacy IRIS/UNAVCO services.
- [NEON](https://www.neonscience.org/) — ecological observations, field measurements, remote sensing; registration may apply.
- [LTER](https://lternet.edu/) — long-term ecological datasets.
- [AmeriFlux](https://ameriflux.lbl.gov/) — ecosystem-atmosphere flux data; registration/use conditions vary.
- [PANGAEA](https://www.pangaea.de/) — Earth/environmental data repository.
- [EarthChem](https://www.earthchem.org/) and [IEDA](https://www.iedadata.org/) — geochemical, marine geology/geophysics, petrology data.
- [OpenTopography](https://opentopography.org/) — high-resolution topography/lidar; account/quota/compute rules may apply.
- [GBIF](https://www.gbif.org/) — global biodiversity occurrence data and APIs.
- [OBIS](https://obis.org/) — marine biodiversity observations/APIs.
- [iNaturalist](https://www.inaturalist.org/) — community observations; record licenses vary.
- [eBird](https://ebird.org/) — bird observations; bulk/API access governed by specific terms.
- [WorldClim](https://www.worldclim.org/) and [CHELSA](https://chelsa-climate.org/) — climate surfaces.
- [IUCN Red List](https://www.iucnredlist.org/) — conservation assessments; check permissions/API terms.
- [BOLD Systems](https://www.boldsystems.org/) — DNA barcode data.
- [FishBase](https://www.fishbase.se/) — fish species/ecology; check use terms.

## 7. Biology, genetics, molecular and biomedical data

### Public sequence and molecular archives
- [NCBI](https://www.ncbi.nlm.nih.gov/) and [NCBI Datasets](https://www.ncbi.nlm.nih.gov/datasets/) — biomedical/molecular databases and genome/gene/virus packages.
- [GenBank](https://www.ncbi.nlm.nih.gov/genbank/) — nucleotide sequences.
- [Sequence Read Archive](https://www.ncbi.nlm.nih.gov/sra) — raw sequencing reads and metadata.
- [Gene Expression Omnibus](https://www.ncbi.nlm.nih.gov/geo/) — functional genomics/expression data.
- [BioProject/BioSample](https://www.ncbi.nlm.nih.gov/bioproject/) — project and sample metadata.
- [European Nucleotide Archive](https://www.ebi.ac.uk/ena/browser/home) — sequence data/programmatic access.
- [UniProt](https://www.uniprot.org/) — protein sequences/annotation.
- [RCSB Protein Data Bank](https://www.rcsb.org/) — macromolecular structures and APIs.
- [AlphaFold DB](https://alphafold.ebi.ac.uk/) — predicted structures, not equivalent to experimental structures.
- [EMDB](https://www.ebi.ac.uk/emdb/) — electron microscopy structures/maps.
- [BMRB](https://bmrb.io/) — biological magnetic resonance.
- [PRIDE](https://www.ebi.ac.uk/pride/) — proteomics.
- [MetaboLights](https://www.ebi.ac.uk/metabolights/) and [Metabolomics Workbench](https://www.metabolomicsworkbench.org/) — metabolomics.
- [ArrayExpress](https://www.ebi.ac.uk/biostudies/arrayexpress) and [BioStudies](https://www.ebi.ac.uk/biostudies/) — functional genomics and study data.

### Human health and sensitive data
- [dbGaP](https://www.ncbi.nlm.nih.gov/gap/) — controlled human genomic/phenotype data; approved access and data-use agreement required.
- [GTEx](https://gtexportal.org/) — gene expression/tissue data; some controlled.
- [TCGA / Genomic Data Commons](https://portal.gdc.cancer.gov/) — cancer genomics; open and controlled tiers.
- [All of Us Researcher Workbench](https://www.researchallofus.org/) — eligibility, training, and use requirements.
- [UK Biobank](https://www.ukbiobank.ac.uk/) — application-based access; fees may apply.
- [NHANES](https://www.cdc.gov/nchs/nhanes/) — U.S. health/nutrition surveys; public and restricted components differ.
- [CDC WONDER](https://wonder.cdc.gov/) and [CDC Data](https://data.cdc.gov/) — public health data.
- [NIH Sharing Policies](https://sharing.nih.gov/) — data-sharing policy and repositories.

**Privacy rule:** Do not identify people, re-identify de-identified records, combine data to expose individuals, or collect private health information. Never download controlled-access human data without approval. Public papers do not remove ethical/legal restrictions on underlying data.

## 8. Neuroscience, cognition, behavior
- [OpenNeuro](https://openneuro.org/) — open neuroimaging datasets using BIDS; license/consent limits apply.
- [DANDI Archive](https://dandiarchive.org/) — neurophysiology datasets using NWB and related standards.
- [Allen Brain Atlas](https://portal.brain-map.org/) — brain cell types, connectivity, gene expression, reference atlases.
- [NeuroMorpho.Org](https://neuromorpho.org/) — neuron morphology.
- [Human Connectome Project](https://www.humanconnectome.org/) — imaging/behavior datasets; access and use requirements vary.
- [NEMAR](https://nemar.org/) — EEG/MEG/neurophysiology data.
- [BIDS](https://bids.neuroimaging.io/) and [NWB](https://www.nwb.org/) — neuroscience data standards.
- [Brainlife](https://brainlife.io/) — neuroinformatics platform; account/compute/data policies apply.
- [Open Ephys](https://www.open-ephys.org/) — electrophysiology tools/community.
- [PhysioNet](https://physionet.org/) — physiological signal datasets; some open, some require credentialing/training.
- [OSF](https://osf.io/) and [ICPSR](https://www.icpsr.umich.edu/) — behavioral/social science study data; restricted collections vary.

## 9. Materials science, chemistry, physical properties
- [Materials Project](https://materialsproject.org/) — computational materials properties/API; account/key and terms apply.
- [NOMAD](https://nomad-lab.eu/) — materials data repository/analysis ecosystem.
- [Materials Cloud](https://www.materialscloud.org/) — materials data/workflows.
- [AFLOW](https://aflow.org/) and [OQMD](https://oqmd.org/) — computational materials databases.
- [NIST Chemistry WebBook](https://webbook.nist.gov/chemistry/) and [NIST Data](https://www.nist.gov/data) — thermochemical, spectroscopic, standards/reference data.
- [PubChem](https://pubchem.ncbi.nlm.nih.gov/) — substances, bioassays, APIs.
- [ChemSpider](https://www.chemspider.com/) — chemical search; service terms apply.
- [Crystallography Open Database](https://www.crystallography.net/cod/) — open crystal structures.
- [Cambridge Structural Database](https://www.ccdc.cam.ac.uk/structures/) — major crystallographic resource; access/license may be restricted.
- [Materials Data Facility](https://materialsdatafacility.org/) — materials research data services.

## 10. Mathematics, physics constants, reference data
- [NIST Constants, Units, and Uncertainty](https://physics.nist.gov/cuu/) — CODATA constants and SI.
- [Particle Data Group](https://pdg.lbl.gov/) — particle properties/reviews.
- [OEIS](https://oeis.org/) — integer sequences; discovery aid, not proof of a conjecture.
- [LMFDB](https://www.lmfdb.org/) — mathematical objects and computational data.
- [DLMF](https://dlmf.nist.gov/) — NIST Digital Library of Mathematical Functions.
- [OpenML](https://www.openml.org/) and [UCI Repository](https://archive.ics.uci.edu/) — machine-learning datasets; check provenance/license.

## 11. Government, economics, demographics, social science
- [Data.gov](https://data.gov/) — U.S. federal data catalog; records often point to agency hosts.
- [Census APIs](https://www.census.gov/data/developers/data-sets.html) and [ACS](https://www.census.gov/programs-surveys/acs/data.html) — population, housing, community data.
- [BLS](https://www.bls.gov/data/) — employment, wages, prices, labor statistics.
- [BEA](https://www.bea.gov/data) — GDP, income, regional accounts, trade.
- [FRED](https://fred.stlouisfed.org/) and [Federal Reserve](https://www.federalreserve.gov/data.htm) — economic/financial series.
- [World Bank](https://data.worldbank.org/), [OECD](https://data-explorer.oecd.org/), [UN Data](https://data.un.org/), [IMF](https://www.imf.org/en/Data), [Eurostat](https://ec.europa.eu/eurostat/), [BIS](https://www.bis.org/statistics/) — international statistics.
- [Our World in Data](https://ourworldindata.org/) — curated datasets/charts; trace to primary sources.
- [IPUMS](https://www.ipums.org/) — harmonized census/survey data; free registration and use agreements.
- [ICPSR](https://www.icpsr.umich.edu/) — social science datasets; public and restricted access.
- [GSS](https://gss.norc.org/), [ANES](https://electionstudies.org/), [World Values Survey](https://www.worldvaluessurvey.org/), [UK Data Service](https://ukdataservice.ac.uk/) — survey/social science sources and access tiers.

## 12. Archaeology, anthropology, history, cultural collections
- [Open Context](https://opencontext.org/) — archaeological/research data.
- [tDAR](https://www.tdar.org/) — Digital Archaeological Record; access terms vary.
- [Archaeology Data Service](https://archaeologydataservice.ac.uk/) — UK archaeology archives/data.
- [DANS](https://dans.knaw.nl/) — Dutch research data archive, including humanities/archaeology.
- [Europeana](https://www.europeana.eu/) — European cultural collections/API.
- [Smithsonian Open Access](https://www.si.edu/openaccess) — eligible open images/metadata.
- [Getty Research Portal](https://portal.getty.edu/) — digitized art-history/cultural publications.
- [Library of Congress](https://www.loc.gov/collections/) and [National Archives Catalog](https://catalog.archives.gov/) — historical records, maps, photos, documents, APIs.
- [DPLA](https://dp.la/) — U.S. cultural heritage discovery.
- [Internet Archive](https://archive.org/), [HathiTrust](https://www.hathitrust.org/), [Trove](https://trove.nla.gov.au/) — digitized books, newspapers, and collections; rights vary.
- [Pleiades](https://pleiades.stoa.org/) and [World Historical Gazetteer](https://whgazetteer.org/) — historical place data.
- [Wikidata](https://www.wikidata.org/) — linked data; verify against primary sources.
- [OpenStreetMap](https://www.openstreetmap.org/) — volunteered geographic data; ODbL and attribution apply.

## 13. Language, linguistics, cultural knowledge
- [CLARIN](https://www.clarin.eu/) — language resources; access varies by collection.
- [ELAR](https://www.elararchive.org/) — endangered-language recordings; community-defined restrictions often apply.
- [OLAC](http://www.language-archives.org/) — language archive metadata.
- [Glottolog](https://glottolog.org/) — language classification/bibliographies.
- [WALS](https://wals.info/) — World Atlas of Language Structures.
- [Universal Dependencies](https://universaldependencies.org/) — multilingual treebanks.
- [OPUS](https://opus.nlpl.eu/) — parallel corpora; corpus licenses vary.
- [Mozilla Common Voice](https://commonvoice.mozilla.org/) — contributed speech data; check version/license.
- [Leipzig Corpora](https://wortschatz.uni-leipzig.de/en/download/) — multilingual text corpora.
- [Wikimedia dumps](https://dumps.wikimedia.org/) — lexical/encyclopedic data under Wikimedia licenses.

## 14. Citizen science and participatory observation
Participation can produce observations/annotations, but it does not automatically grant unrestricted raw research data. Check project terms.
- [Zooniverse](https://www.zooniverse.org/) — classification/annotation projects in astronomy, ecology, documents, and more.
- [NASA Citizen Science](https://science.nasa.gov/citizen-science/) and [GLOBE Observer](https://observer.globe.gov/) — public science projects and Earth observations.
- [iNaturalist](https://www.inaturalist.org/) and [eBird](https://ebird.org/) — biodiversity/bird observations; record-level licenses and bulk/API terms vary.
- [Globe at Night](https://globeatnight.org/) — night-sky brightness observations.
- [Safecast](https://safecast.org/) — community environmental radiation measurements.
- [OpenStreetMap](https://www.openstreetmap.org/) — collaborative mapping.
- [SciStarter](https://scistarter.org/) — discover participatory research.
- [CoCoRaHS](https://www.cocorahs.org/) — volunteer precipitation observations.
- [PurpleAir](https://www.purpleair.com/) and [OpenAQ](https://openaq.org/) — air-quality sensor data and APIs.
- [Foldit](https://fold.it/) — citizen science in protein structure and related problems.

## 15. Legitimate request pathways

Do not omit valuable data merely because it is not a one-click download. Record the legitimate access route and requirements.

- **Free account/API key:** NASA Earthdata, NOAA services, Materials Project, and many archives.
- **Researcher registration:** some archives require an account, affiliation, or stated purpose.
- **Data-use agreement/controlled access:** human genomics, health, clinical, sensitive ecological locations, and social-science microdata.
- **Observing proposal:** telescope time and new observations; calls specify eligibility, review, and proprietary periods.
- **Archive helpdesk request:** missing metadata, unusual formats, calibration files, legacy releases, or access clarification.
- **Collaboration/institutional agreement:** unpublished experiment data, proprietary instrument data, controlled collections.
- **Public-records request:** government records not already public, using applicable lawful processes; not a way to obtain private data or bypass protections.
- **Paid access:** last resort only after open alternatives and legitimate free routes are evaluated. Fees may be unavoidable; access is never guaranteed.

### Request template
Provide dataset/instrument/project name and identifier; research question; date range/location/coordinates/targets/variables/data level; raw vs calibrated vs processed needs; preferred format and whether a small sample suffices; intended analysis/publication/redistribution; honest affiliation/eligibility; privacy/storage arrangements; willingness to cite and follow terms; precise question about access, cost, embargo, API, quota, or release date.

Never claim affiliations, credentials, approvals, or intended uses that we do not have.

## 16. How to request, contribute, and collaborate
- Join public forums and data-user communities; search documentation and prior answers first.
- Ask for the smallest useful sample.
- Ask whether a release, calibration package, or documentation already exists.
- Ask about API, bulk download, cloud bucket, query service, proposal route, and rate limits.
- Learn proposal eligibility when new instrument observations are needed.
- Participate in citizen-science projects when contributions and terms are appropriate.
- Publish derived datasets with source references, processing code, parameters, and licenses; consider Zenodo or a disciplinary repository and DOI.
- Do not redistribute source data unless the license permits it; linking to the custodian may be the right sharing method.

## 17. Acquisition and preservation protocol

### Discovery record
- Stable internal dataset ID, title, description.
- Custodian, creator, publisher, project, instrument.
- Original landing page, API endpoint, DOI/accession/persistent ID.
- Related papers, documentation, search terms, query parameters.

### Access and rights
- License name/URL, or explicitly unknown.
- Access status: open, registered, API-key, embargoed, proposal, controlled, paid, unavailable.
- Attribution/citation, redistribution/derivative restrictions.
- Privacy, ethics, data-use conditions.
- Rate limits, quotas, cost risks.

### Technical integrity
- UTC retrieval timestamp; version/release/collection/date range.
- File list, sizes, formats, checksums.
- Schema, units, coordinate system, calibration, quality flags, missing-data rules.
- Original metadata and README preserved.
- Download method, API query, tool version.
- Raw data read-only; derived products separate.

### Scientific fitness
- Measurement vs simulation vs synthetic/derived data.
- Instrument/method and calibration context.
- Sampling design, bias, uncertainty, caveats, coverage.
- Whether the data support the intended inference.
- Independent comparison/validation sources.
- Complete, sample, subset, or transformed product status.

### Storage
- Do not commit large data files to ordinary Git.
- Use Git for manifests, scripts, docs, small examples, and analysis.
- Use DataLad/git-annex, DVC, institutional archives, or object storage for large holdings.
- Keep independent backups; verify checksums after transfer and periodically.
- Keep controlled data out of public repositories, public notebooks, and unapproved cloud services.

## 18. Initial priority order
1. General discovery: Zenodo, Dataverse, re3data, OpenAlex, Crossref, DataCite, arXiv, PubMed/Europe PMC, NASA ADS/SciX.
2. Physics: CERN Open Data, ATLAS/CMS tutorials, HEPData, PDG, GWOSC.
3. Astronomy/SETI: Breakthrough Listen, MAST, Gaia, ESO, ALMA, NRAO, SDSS, HEASARC.
4. Earth systems: NOAA NCEI, NASA Earthdata, USGS, Copernicus, Argo, NEON, PANGAEA, EarthScope.
5. Biology/ecology: NCBI/SRA/GEO, ENA, UniProt, PDB, GBIF, OBIS, OpenNeuro, DANDI.
6. Materials/chemistry: NIST, Materials Project, NOMAD, AFLOW, OQMD, PubChem.
7. Social/humanities: Data.gov, Census, BLS, BEA, World Bank, OECD, ICPSR, Open Context, ADS, Smithsonian.
8. Participation: Zooniverse, NASA Citizen Science, GLOBE Observer, iNaturalist, eBird, Globe at Night, Safecast.

## 19. Official starting points
- NASA Open Data: https://data.nasa.gov/ ; NASA Science Data: https://science.data.nasa.gov/ ; Earthdata: https://www.earthdata.nasa.gov/
- NOAA NCEI: https://www.ncei.noaa.gov/ ; NCEI API docs: https://www.ncei.noaa.gov/support/access-data-service-api-user-documentation
- CERN Open Data: https://opendata.cern.ch/ ; CERN Open Science: https://openscience.cern/research-data-management-open-data/ ; ATLAS: https://opendata.atlas.cern/
- Breakthrough Listen: https://seti.berkeley.edu/opendata ; ESO: https://archive.eso.org/ ; GWOSC: https://gwosc.org/
- OpenAlex: https://openalex.org/ ; Zenodo: https://zenodo.org/ ; re3data: https://www.re3data.org/ ; FAIRsharing: https://fairsharing.org/
- NCBI: https://www.ncbi.nlm.nih.gov/ ; ENA: https://www.ebi.ac.uk/ena/ ; GBIF: https://www.gbif.org/
- USGS: https://www.usgs.gov/ ; EarthScope: https://www.earthscope.org/ ; Data.gov: https://data.gov/
