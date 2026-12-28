# How is Switzerland warming?

This is a statistical analysis of the homogeneous data series from the climate stations of the Swiss National Basic Climatological Network (Swiss NBCN).

## Key findings
- There is an increased warming rate from 1980 onward (95 % CI 1968 to 1995). The test for a break year gives p < 0.001.
- The warming rate rose from 0.07 °C per decade in 1864-1980 (95 % CI 0.04 to 0.11 °C per decade) to 0.49 °C per decade in 1980-2025 (95 % CI 0.30 to 0.62 °C per decade).
- In the period 1980 to 2025, higher stations seem to warm more slowly. In numbers, every kilometer of altitude gained decreases the rate by 0.028 °C per decade (95 % CI of 0.003 to 0.052 °C per decade). The evidence for this is weak.
- Summer has the highest estimated warming rate in the period 1980-2025. It warmed 0.28 °C per decade faster than fall (95 % CI 0.10 to 0.47 °C per decade), but we cannot conclude statistically that summer warms faster than winter or spring. 

![Plot of hinge model and yearly mean temperature](figures/hinge.png)

## Data
- Climate stations - Homogeneous data series (Source: MeteoSwiss, License: CC-BY, Link: https://data.geo.admin.ch/browser/index.html#/collections/ch.meteoschweiz.ogd-nbcn, Download date: December 28 2026)
- Only data up to 2025 is considered for reproducibility (except the last winter includes January and February 2026).
- Only stations with all the relevant data were used. As a result, sections (1) and (3) of the notebook only use 20 of the 29 stations.
- Seasons belong to the year in which they start.

## Methods
- Linear, quadratic and piecewise linear OLS models were fitted, and we compared them by looking at the autocorrelation functions of their residuals and their Tukey-Anscombe plots.
- The confidence intervals were computed with block bootstrap or the Newey–West estimator.
- The break year was chosen in the range 1900-1999 as the RSS minimizer, and the test for the existence of a break year uses block bootstrap and takes the search into account.
- To compare the seasons, we look for each pair of seasons at their warming rate difference and use Bonferroni's correction.

## Limitations
- For the yearly mean temperature in Switzerland we use a simple average of the homogeneous yearly mean temperatures of 20 stations.
- Only 3 of the 29 stations are above 2 km. 
- The confidence interval for the altitude effect almost includes 0, which would mean there is no effect.
- The mean temperature of a season is a simple average of the homogeneous mean temperatures of its months.

## How to run
Requires Python 3.11 or newer. Run


```
git clone https://github.com/o-merz/temperature-switzerland.git
cd temperature-switzerland
pip install -r requirements.txt
jupyter lab analysis.ipynb
```

in a terminal. Then run all notebook cells. The data is downloaded from MeteoSwiss, so an internet connection is needed.