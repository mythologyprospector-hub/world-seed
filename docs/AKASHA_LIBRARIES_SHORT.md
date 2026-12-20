# Akasha Libraries — Short Checklist

A compact field checklist for the extended inventory in [AKASHA_LIBRARIES_EXTENDED.md](AKASHA_LIBRARIES_EXTENDED.md). Use the extended file for context, access conditions, and specialist links.

## 1. National and public memory institutions
- [ ] Library of Congress — loc.gov API, Chronicling America, MARC, datasets, maps, manuscripts, audio/video.
- [ ] US National Archives (NARA) — federal records, military/diplomatic records, photographs, maps.
- [ ] National Library of Medicine — PubMed, PubMed Central, Bookshelf, medical history.
- [ ] British Library; BnF/Gallica; German National Library; National Diet Library Japan.
- [ ] National Library of Australia/Trove; Library and Archives Canada; National Library of Scotland/Wales.
- [ ] National Library of Israel; Qatar National Library; National Library of China.
- [ ] DPLA; Europeana; World Digital Library legacy collections.

## 2. University and research libraries
- [ ] Harvard/HOLLIS; Yale/Beinecke; Princeton; Stanford; MIT/DSpace.
- [ ] Berkeley; UCLA; Chicago; Michigan/Deep Blue; Cornell/eCommons; Duke; Johns Hopkins.
- [ ] Oxford/Bodleian; Cambridge; ETH Zürich; Edinburgh; Leiden; Utrecht.
- [ ] Toronto; McGill; Australian National University.
- [ ] Search each institution's catalog, digital collections, special collections, institutional repository, thesis repository, and research-data repository.

## 3. Union catalogs and scholarly discovery
- [ ] WorldCat; Library of Congress Catalog and Authorities; KVK; Jisc Library Hub.
- [ ] OpenAlex; Crossref; DataCite Commons; OpenAIRE; BASE; CORE.
- [ ] Google Scholar and Semantic Scholar as discovery layers; verify publisher/repository versions.

## 4. Books, journals, and open scholarly texts
- [ ] Internet Archive/Open Library; Project Gutenberg; Standard Ebooks; HathiTrust/HTRC.
- [ ] DOAB; OAPEN; Open Textbook Library; National Academies Press.
- [ ] DOAJ; JSTOR Open Content; PubMed Central; ERIC.
- [ ] arXiv; bioRxiv; medRxiv; SSRN; PhilPapers; OSF; Zenodo; Figshare; Dryad.
- [ ] Check edition, peer-review status, license, and whether full text is actually accessible.

## 5. Ancient and historical source corpora
- [ ] Perseus; Scaife; Open Greek and Latin; TLG; PHI Latin; Digital Latin Library.
- [ ] Oxyrhynchus Papyri; Trismegistos; Papyri.info; Duke Databank of Documentary Papyri; APIS.
- [ ] Digital Scriptorium; Parker Library; International Dunhuang Programme; Vatican DigiVatLib; Bodleian Digital; Cambridge Digital; e-codices.
- [ ] CDLI; ORACC; ETCSL; Hethitology Portal; Digital Egypt; UCLA Encyclopedia of Egyptology.
- [ ] SuttaCentral; 84000; BDRC; GRETIL; SARIT; Muktabodha; Gandhari.org.
- [ ] Quranic Arabic Corpus; Corpus Coranicum; Sefaria; Dead Sea Scrolls Digital Library.
- [ ] Coptic SCRIPTORIUM; Syriaca.org; EEBO/ESTC; dLOC.

## 6. Alexandria / lost knowledge research
- [ ] Do not assume any surviving collection is the intact Library of Alexandria or that a text was held there.
- [ ] Search fragments, quotations, scholia, papyri, manuscript catalogs, translations, and later transmission traditions.
- [ ] Search Greek, Latin, Syriac, Arabic, Armenian, Coptic, Hebrew, Persian, and other relevant languages.
- [ ] Distinguish complete work, fragment, quotation, paraphrase, title-only notice, and scholarly reconstruction.
- [ ] Treat Oxyrhynchus as a major independent papyrus corpus—not as the lost Alexandrian library itself.
- [ ] Modern Bibliotheca Alexandrina is a modern institution, not the recovered ancient collection.

## 7. Newspapers, maps, images, sound, and film
- [ ] Chronicling America; Trove Newspapers; Papers Past; Welsh Newspapers Online; Delpher; Gallica press.
- [ ] David Rumsey Map Collection; Old Maps Online; USGS; NARA Cartographic Records.
- [ ] Smithsonian Open Access; Met Open Access; Getty Research Portal/Vocabularies.
- [ ] NASA Images; Library of Congress National Jukebox; American Archive of Public Broadcasting.
- [ ] Internet Archive Audio; Freesound; Prelinger Archives; British Pathé (rights often apply).

## 8. Specialized reference and research libraries
- [ ] Biodiversity Heritage Library; Botanicus; EOL; JSTOR Global Plants.
- [ ] NASA ADS; INSPIRE-HEP; zbMATH Open; MathSciNet (licensed).
- [ ] PhilPapers; ERIC; PsyArXiv.
- [ ] Open Context; tDAR; Archaeology Data Service; ARIADNE.

## 9. Software-library ecosystems
- [ ] Python Standard Library; PyPI; Python Packaging Guide.
- [ ] uv; pip; conda-forge; Mamba/Micromamba; Bioconda; Pixi.
- [ ] Jupyter/IPython; NumPy; SciPy; pandas; Polars; xarray; Dask; SymPy; Numba; JAX.
- [ ] scikit-learn; statsmodels; PyMC/ArviZ; PyTorch; Matplotlib/Plotly.
- [ ] Astropy; SunPy; ObsPy; MetPy; Iris; Biopython; scikit-bio; RDKit; MDAnalysis; OpenMM.
- [ ] MNE-Python; nibabel; nilearn; scikit-image; OpenCV.
- [ ] Rasterio; GeoPandas; Shapely; PyProj; Cartopy; h5py; Zarr; netCDF4; PyArrow; DuckDB.
- [ ] R/CRAN/Bioconductor; Julia; GNU Octave; SageMath; Maxima; GAP; PARI/GP.
- [ ] GSL; Boost; Eigen; PETSc; Trilinos; OpenFOAM; FEniCSx; LAMMPS; GROMACS; Quantum ESPRESSO.

## 10. Metadata, preservation, and access
- [ ] IIIF; OAI-PMH; Dublin Core; MODS; METS; PREMIS; MARC 21; BIBFRAME; TEI; EAD; CIDOC CRM.
- [ ] Wikidata; ORCID; ROR; DOI/Crossref/DataCite; ARK.
- [ ] BagIt; RO-Crate; FAIR; OAIS; LOCKSS/CLOCKSS; Wayback Machine.
- [ ] Record source, stable ID, edition/version, provenance, rights, access state, retrieval date, format, checksum, and citation.
- [ ] Separate catalog discovery from local downloads; a record can be useful even when the object is restricted.
- [ ] Respect copyright, licenses, paywalls, embargoes, privacy, Indigenous/community protocols, and institutional rules.
- [ ] Request access legitimately through librarians, archives, interlibrary loan, research appointments, and collection staff.
- [ ] Never assume free-to-read means public domain, open license, bulk-download permission, or unrestricted reuse.

## First implementation order
1. [ ] Create a structured source registry and Zotero library.
2. [ ] Learn LoC API, IIIF, OAI-PMH, and repository metadata.
3. [ ] Build a local metadata index (SQLite/DuckDB) before accumulating huge files.
4. [ ] Add OCR, full-text search, and corpus tooling when needed.
5. [ ] Preserve provenance, checksums, licenses, scripts, and redundant backups.
6. [ ] Add specialist packages or paid/institutional access only when a concrete research question justifies it.
