# Optimizing Vehicle Placement in Unmarked Parking Areas with Metaheuristics

[![DOI](https://img.shields.io/badge/DOI-10.3390%2Fapp15126416-1f6feb)](https://doi.org/10.3390/app15126416)
[![Journal](https://img.shields.io/badge/Applied%20Sciences-2025%2C%2015(12)%2C%206416-12324a)](https://www.mdpi.com/2076-3417/15/12/6416)
[![Open access PDF](https://img.shields.io/badge/PDF-open%20access-c62828)](paper/Husrevoglu_et_al_2025_Applied_Sciences_15_6416.pdf)
[![Article license: CC BY 4.0](https://img.shields.io/badge/Article-CC%20BY%204.0-2e7d32)](https://creativecommons.org/licenses/by/4.0/)
[![Cite this work](https://img.shields.io/badge/Cite-BibTeX%20%7C%20RIS%20%7C%20EndNote-6a1b9a)](#how-to-cite)

Official code and data for the peer-reviewed article:

> **Hüsrevoğlu, M.; Janowski, A.; Karkınlı, A.E.** Optimizing Vehicle Placement in the Residual Spaces of Unmarked Parking Areas: A Comparative Study of Heuristic Methods. *Applied Sciences* **2025**, *15*(12), 6416. **https://doi.org/10.3390/app15126416**

[Read online](https://www.mdpi.com/2076-3417/15/12/6416) · [Download PDF](paper/Husrevoglu_et_al_2025_Applied_Sciences_15_6416.pdf) · [Copy a citation](#how-to-cite) · [Results](#key-results) · [Run the code](#quick-start) · [Türkçe özet](#türkçe-özet)

![Best vehicle layouts found by MDE in the three parking scenarios](figures/social_preview.png)

## Publication details

| | |
|---|---|
| **Title** | Optimizing Vehicle Placement in the Residual Spaces of Unmarked Parking Areas: A Comparative Study of Heuristic Methods |
| **Authors** | Mustafa Hüsrevoğlu [![ORCID](https://img.shields.io/badge/ORCID-0000--0003--1324--9617-a6ce39)](https://orcid.org/0000-0003-1324-9617)<br>Artur Janowski (corresponding author) [![ORCID](https://img.shields.io/badge/ORCID-0000--0002--5535--408X-a6ce39)](https://orcid.org/0000-0002-5535-408X)<br>Ahmet Emin Karkınlı [![ORCID](https://img.shields.io/badge/ORCID-0000--0001--7216--6251-a6ce39)](https://orcid.org/0000-0001-7216-6251) |
| **Affiliations** | Niğde Ömer Halisdemir University, Türkiye; University of Warmia and Mazury in Olsztyn, Poland |
| **Journal** | *Applied Sciences* (MDPI), ISSN 2076-3417 |
| **Volume, issue, article** | 15 (12), 6416 |
| **Published** | 6 June 2025 |
| **DOI** | [10.3390/app15126416](https://doi.org/10.3390/app15126416) |
| **Keywords** | unmarked parking; heuristic optimization; swarm intelligence; vehicle placement; particle swarm optimization; artificial bee colony; colony-based search algorithm; multi-population based differential evolution; gray wolf optimizer; smart parking |

## What this study does

Cars parked in an area without marked bays leave irregular gaps. This study asks how many more vehicles of different sizes fit into those gaps, and where. It treats the question as a continuous optimization problem and compares seven metaheuristic algorithms on two parking areas under three scenarios, with 30 repetitions each.

- **Problem:** place a Citroën Ami, a VW Crafter and as many standard cars as possible without crossing the parking boundary or overlapping parked vehicles.
- **Algorithms:** ABC, CSA, GWO, HHO, MDE, PSO and PPSO.
- **Data:** parking and occupied areas as shapefiles (EPSG:3857), included in this repository.
- **Main finding:** MDE reached the highest vehicle count in all three scenarios (13, 13 and 10). CSA matched it in Scenarios 1 and 2.

## How to cite

If you use this code, the parking data or the results, please cite the article. GitHub's **"Cite this repository"** button (right-hand panel) gives the same reference.

**BibTeX**

```bibtex
@article{Husrevoglu2025VehiclePlacement,
  author    = {H{\"u}srevo{\u{g}}lu, Mustafa and Janowski, Artur and Kark{\i}nl{\i}, Ahmet Emin},
  title     = {Optimizing Vehicle Placement in the Residual Spaces of Unmarked Parking Areas: A Comparative Study of Heuristic Methods},
  journal   = {Applied Sciences},
  year      = {2025},
  volume    = {15},
  number    = {12},
  pages     = {6416},
  publisher = {MDPI},
  issn      = {2076-3417},
  doi       = {10.3390/app15126416},
  url       = {https://doi.org/10.3390/app15126416}
}
```

**Import into a reference manager:** [BibTeX (.bib)](citation/husrevoglu2025.bib) · [RIS (.ris) for Zotero, Mendeley, EndNote](citation/husrevoglu2025.ris) · [EndNote (.enw)](citation/husrevoglu2025.enw) · [CSL-JSON](citation/husrevoglu2025.csl.json)

**APA (7th)**

```text
Hüsrevoğlu, M., Janowski, A., & Karkınlı, A. E. (2025). Optimizing vehicle placement in the residual spaces of unmarked parking areas: A comparative study of heuristic methods. Applied Sciences, 15(12), 6416. https://doi.org/10.3390/app15126416
```

**IEEE**

```text
M. Hüsrevoğlu, A. Janowski, and A. E. Karkınlı, "Optimizing Vehicle Placement in the Residual Spaces of Unmarked Parking Areas: A Comparative Study of Heuristic Methods," Applied Sciences, vol. 15, no. 12, p. 6416, Jun. 2025, doi: 10.3390/app15126416.
```

<details>
<summary><b>More styles: MDPI/ACS, MLA, Chicago, Harvard, Vancouver</b></summary>

**MDPI / ACS**

```text
Hüsrevoğlu, M.; Janowski, A.; Karkınlı, A.E. Optimizing Vehicle Placement in the Residual Spaces of Unmarked Parking Areas: A Comparative Study of Heuristic Methods. Appl. Sci. 2025, 15, 6416. https://doi.org/10.3390/app15126416
```

**MLA (9th)**

```text
Hüsrevoğlu, Mustafa, et al. "Optimizing Vehicle Placement in the Residual Spaces of Unmarked Parking Areas: A Comparative Study of Heuristic Methods." Applied Sciences, vol. 15, no. 12, June 2025, p. 6416, https://doi.org/10.3390/app15126416.
```

**Chicago (author-date)**

```text
Hüsrevoğlu, Mustafa, Artur Janowski, and Ahmet Emin Karkınlı. 2025. "Optimizing Vehicle Placement in the Residual Spaces of Unmarked Parking Areas: A Comparative Study of Heuristic Methods." Applied Sciences 15 (12): 6416. https://doi.org/10.3390/app15126416.
```

**Harvard**

```text
Hüsrevoğlu, M., Janowski, A. and Karkınlı, A.E. (2025) 'Optimizing vehicle placement in the residual spaces of unmarked parking areas: a comparative study of heuristic methods', Applied Sciences, 15(12), 6416. Available at: https://doi.org/10.3390/app15126416.
```

**Vancouver**

```text
Hüsrevoğlu M, Janowski A, Karkınlı AE. Optimizing vehicle placement in the residual spaces of unmarked parking areas: a comparative study of heuristic methods. Appl Sci. 2025;15(12):6416. doi:10.3390/app15126416
```

</details>

## Key results

All values come from the article. Each algorithm was run 30 times per scenario. "Failed" means no feasible solution was found.

**Maximum number of additional vehicles placed**

| Scenario | ABC | CSA | GWO | HHO | **MDE** | PSO | PPSO |
|---|:-:|:-:|:-:|:-:|:-:|:-:|:-:|
| 1. Parallel, no rotation | 12 | **13** | 12 | 11 | **13** | 11 | 12 |
| 2. Parallel, rotation up to 45° | 10 | **13** | Failed | 11 | **13** | Failed | 10 |
| 3. Perpendicular, 0° to 180° | 9 | 9 | 8 | 7 | **10** | 7 | 9 |

**Success rate for the highest vehicle counts (share of the 30 runs)**

| Scenario | ABC | CSA | GWO | HHO | **MDE** | PSO | PPSO |
|---|:-:|:-:|:-:|:-:|:-:|:-:|:-:|
| 1. 12 or 13 vehicles | 7% | **93%** | 7% | 0% | 90% | 0% | 13% |
| 2. 12 or 13 vehicles | 0% | 67% | 0% | 0% | **87%** | 0% | 0% |
| 3. 9 or 10 vehicles | 27% | 33% | 0% | 0% | **47%** | 0% | 3% |

**Mean solution time in seconds, at each algorithm's own maximum count**

| Scenario | ABC | CSA | GWO | HHO | **MDE** | PSO | PPSO |
|---|--:|--:|--:|--:|--:|--:|--:|
| 1 | 36.19 | 36.68 | 54.32 | 188.51 | 19.21 | 3.16 | 69.06 |
| 2 | 14.44 | 42.21 | Failed | 260.72 | 13.05 | Failed | 46.18 |
| 3 | 14.91 | 27.88 | 29.15 | 34.22 | 9.65 | 12.66 | 69.63 |

These times are not a like-for-like speed ranking, because the algorithms stop at different vehicle counts. PSO is quickest in Scenario 1 but places 11 vehicles, against 13 for MDE. At 13 vehicles, MDE took 19.21 s and CSA 36.68 s.

<details>
<summary><b>Figures from the article</b></summary>

![Two parking areas with already occupied spaces](figures/fig1_parking_areas.png)
*Figure 1. Parking areas and occupied spaces.*

![Flowchart of the vehicle placement optimization](figures/fig2_workflow.png)
*Figure 2. Workflow of the optimization process.*

![Bar charts of vehicle count, success rate and time for seven algorithms](figures/fig3_performance_comparison.png)
*Figure 3. Performance comparison of optimization methods.*

![Best parking layouts for each algorithm and scenario](figures/fig4_best_arrangements.png)
*Figure 4. Best parking arrangements achieved by each optimization method.*

Figures: Hüsrevoğlu et al. (2025), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Resized from the originals.

</details>

## Quick start

```bash
git clone https://github.com/Aekarkinli/Metaheuristic-Optimizing-Vehicle-Placement.git
cd Metaheuristic-Optimizing-Vehicle-Placement
pip install -r requirements.txt
```

Each script is self-contained. Before running one, open it and set the parameters near the top for the scenario you want. The file names in the scripts are placeholders (`parking_area.shp`, `occupied_area.shp`), and the default angles differ between scripts, so set all of these values:

| Parameter in the script | Scenario 1 | Scenario 2 | Scenario 3 |
|---|---|---|---|
| `parking_shapefile` | `parking_area_1.shp` | `parking_area_1.shp` | `parking_area_2.shp` |
| `occupied_shapefile` | `occupied_area_1.shp` | `occupied_area_1.shp` | `occupied_area_2.shp` |
| `angle_min`, `angle_max` | 90, 90 | 45, 90 | 0, 180 |
| `cost_threshold` | 30 | 30 | 10 |
| `num_repeats` | 30 | 30 | 30 |
| `trial_offset` | 4 | 4 | 3 |
| `max_possibble_adjustment` | 0 | 0 | 4 |

Then run, for example:

```bash
python MDE_parking_optimization.py
```

Set `num_repeats = 1` for a first test. Plots open in windows that must be closed for the script to continue. To run without windows, set the environment variable `MPLBACKEND=Agg`.

## Repository contents

| Path | Content |
|---|---|
| `ABC_`, `CSA_`, `GWO_`, `HHO_`, `MDE_`, `PPSO_`, `PSO_parking_optimization.py` | One script per algorithm |
| `parking_area_1.*`, `occupied_area_1.*` | Shapefiles for Scenarios 1 and 2 |
| `parking_area_2.*`, `occupied_area_2.*` | Shapefiles for Scenario 3 |
| [`paper/`](paper) | Published article (PDF, CC BY 4.0) |
| [`figures/`](figures) | Figures from the article |
| [`citation/`](citation) | BibTeX, RIS, EndNote and CSL-JSON records |

Each run writes an Excel summary (`optimization_results_<algorithm>.xlsx`), layout and convergence plots (`optimal_placement_*.png`, `progression_*.png`) and the placed vehicles as shapefiles (`optimal_parking_*.shp`), in relative and original coordinates. The ABC script leaves the algorithm name out of its file names.

## Algorithms and original sources

Please also cite the original source of any algorithm you use.

| Algorithm | Source |
|---|---|
| Artificial Bee Colony (ABC) | Karaboga & Basturk (2007), [10.1007/s10898-007-9149-x](https://doi.org/10.1007/s10898-007-9149-x) |
| Colony-Based Search Algorithm (CSA) | Civicioglu & Besdok (2024), [10.1016/j.asoc.2023.111162](https://doi.org/10.1016/j.asoc.2023.111162) |
| Grey Wolf Optimizer (GWO) | Mirjalili et al. (2014), [10.1016/j.advengsoft.2013.12.007](https://doi.org/10.1016/j.advengsoft.2013.12.007) |
| Harris Hawks Optimization (HHO) | Heidari et al. (2019), [10.1016/j.future.2019.02.028](https://doi.org/10.1016/j.future.2019.02.028) |
| Multi-Population Based Differential Evolution (MDE) | Karkınlı (2023), [10.1007/s00521-022-07969-w](https://doi.org/10.1007/s00521-022-07969-w) |
| Particle Swarm Optimization (PSO) | Kennedy & Eberhart (1995), [10.1109/ICNN.1995.488968](https://doi.org/10.1109/ICNN.1995.488968) |
| Phasor Particle Swarm Optimization (PPSO) | Ghasemi et al. (2019), [10.1007/s00500-018-3536-8](https://doi.org/10.1007/s00500-018-3536-8) |

## Frequently asked questions

**Which algorithm placed the most vehicles?**
MDE, with 13, 13 and 10 vehicles in Scenarios 1, 2 and 3. CSA also reached 13 in Scenarios 1 and 2 and had a slightly higher success rate in Scenario 1 (93% against 90%).

**Can I use my own parking area?**
Yes. Provide one polygon shapefile for the parking area and one for the occupied spaces, both in the same metric coordinate system, and set their names in the script.

**May I share the article PDF?**
Yes. The article is open access under CC BY 4.0, which allows sharing and adaptation with attribution.

## Türkçe özet

Bu depo, *Applied Sciences* dergisinde yayımlanan makalenin kodlarını ve verilerini içerir. Çalışma, çizgisiz park alanlarında park etmiş araçların arasında kalan boşluklara en fazla sayıda aracın nasıl yerleştirilebileceğini inceler. Yedi metasezgisel algoritma (ABC, CSA, GWO, HHO, MDE, PSO, PPSO) iki park alanında ve üç senaryoda karşılaştırılmıştır. MDE üç senaryoda da en yüksek araç sayısına ulaşmıştır (13, 13 ve 10).

Kodu, veriyi veya sonuçları kullanırsanız lütfen makaleye atıf yapın: [atıf biçimleri](#how-to-cite), [DOI: 10.3390/app15126416](https://doi.org/10.3390/app15126416).

## License

- **Article and figures** (`paper/`, `figures/`): © 2025 by the authors, licensee MDPI, Basel, Switzerland. [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).
- **Code:** free for academic and non-commercial use with attribution. See [LICENSE.txt](LICENSE.txt).

Questions and bug reports are welcome in [Issues](https://github.com/Aekarkinli/Metaheuristic-Optimizing-Vehicle-Placement/issues).
