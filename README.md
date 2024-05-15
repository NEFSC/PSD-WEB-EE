# EE
Code for identifying and downloading data from the US Geological Survey's (USGS's) EarthExplorer Application.

### Contents
**EE**
- **download** - Functions for downloading data from EarthExplorer.
- **search** - Functions for building dataset-search and scene-search queries.
- **security** - A function for securely loging into EarthExplorer.

**Notebooks**
- [Dataset Search](https://github.com/JWall5/EE/blob/master/notebooks/dataset_search.ipynb) - Queries the EarthExplorer `dataset-search` endpoint for satellite imagery collections, their name, alias, and a variety of other attributes.
- [Scene Search](https://github.com/JWall5/EE/blob/master/notebooks/scene-search.ipynb) - Queries the EarthExplorer `scene-search` endpoint for satellite images when provided with an area of interest, dataset name (identified by the Dataset Search notebook above), and time constraints.
- [Downloads](https://github.com/JWall5/EE/blob/master/notebooks/downloads.ipynb) - Downloads data locally from EarthExplorer.

### Disclaimer
This repository is a scientific product and is not official communication of the National Oceanic and Atmospheric Administration, or the United States Department of Commerce. All NOAA GitHub project code is provided on an ‘as is’ basis and the user assumes responsibility for its use. Any claims against the Department of Commerce or Department of Commerce bureaus stemming from the use of this GitHub project will be governed by all applicable Federal law. Any reference to specific commercial products, processes, or services by service mark, trademark, manufacturer, or otherwise, does not constitute or imply their endorsement, recommendation or favoring by the Department of Commerce. The Department of Commerce seal and logo, or the seal and logo of a DOC bureau, shall not be used in any manner to imply endorsement of any commercial product or activity by DOC or the United States Government.
