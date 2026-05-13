# Monte Carlo Portfolio Simulation

## Objective
This project uses Monte Carlo simulations to model the future behavior of a diversified investment portfolio under uncertainty.

## Description
The model performs 5000 Monte Carlo simulations using correlated random asset returns generated from a covariance matrix.

The portfolio includes multiple assets with:
- different expected returns
- different risk levels
- correlations between assets

The simulation estimates possible future portfolio values over a 10-year investment horizon.

## Technologies Used
- Python
- NumPy
- Matplotlib

## Techniques Used
- Monte Carlo Simulation
- Portfolio Modeling
- Multivariate Normal Distribution
- Covariance Matrix
- Statistical Analysis
- Portfolio Return Calculation

## Portfolio Parameters

### Initial Capital
- 10000€

### Investment Horizon
- 10 years

### Number of Simulations
- 5000

### Portfolio Weights
- Asset 1: 50%
- Asset 2: 30%
- Asset 3: 20%

## Mathematical Model

Portfolio return:

Rp = wᵀR

Where:
- w = portfolio weights
- R = asset returns

## Results
The model calculates:
- expected portfolio value
- median portfolio value
- 5th percentile (downside risk)
- 95th percentile (upside potential)

The simulation also visualizes the distribution of final portfolio outcomes.

## Simulation Visualization

![Monte Carlo Portfolio Simulation](resaults_portfolio_simulations.png)
