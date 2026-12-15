# Catheter Navigation · Haptic Spiral Tracing

Code for *Quantifying Fine Motor Precision for Catheter Navigation Through Haptic-Based Assessment* (Purdue University Northwest, course TECH 646 research project).

Participants traced three-turn Archimedean spirals in Unity with a **3D Systems Touch** haptic pen. The pen's viscous resistance was either OFF or HIGH. The pipeline measures millimetre-scale tracing error, movement smoothness and sub-movements. It then tests the viscosity effect statistically, checks how reliable the measurements are, and predicts tracing error with machine learning validated by leaving out one participant at a time.

## Highlights (23 participants, 275 traces)
- HIGH viscosity lowered mean tracing error from **0.521 to 0.441 mm** (about 15%). It also made traces **17%** slower and less smooth.
- After adjusting for completion time, the estimated effect is **8.8%**.
- Within-session reliability: ICC(A,1) = 0.71 for mean error and 0.85 for path efficiency.
- Ridge regression predicted tracing error for unseen participants with a mean absolute error of **0.121 mm**, 20.6% better than a baseline that predicts the training mean.
- Movement features alone told OFF from HIGH viscosity with **92%** accuracy.

## Repository contents
| Path | Contents |
| --- | --- |
| `unity/` | Unity experiment: C# scripts, scene, package configuration and project settings |
| `analysis/` | Statistics, plotting, machine learning, first-turn prediction, Ridge regression, reliability (ICC/SEM/MDC) and power analysis |
| `results/` | Summary outputs: statistics (JSON), model metrics, feature importance, reliability and power tables |
| `figures/` | Descriptive, machine-learning and power-analysis plots |

## Data availability
The participant data is **not included**, to protect participant privacy under the IRB protocol. This covers the trial-level and trace-level tables and the per-participant predictions. Only aggregate results are published here. Data may be available from the authors on reasonable request.

## Run the analysis
With the data files placed in `data/processed/`:

```sh
python -m pip install -r requirements.txt
python analysis/journal_statistics.py data/processed/trials_clean.csv --output reproduced_statistics.json
python analysis/plots_v2.py data/processed/trials_clean.csv reproduced_plots
python analysis/spiral_ml.py data/processed/ml_trace_features.csv --out reproduced_ml --classify
python analysis/task_b.py data/processed/trials_clean.csv
python analysis/step3_power.py data/processed/trials_clean.csv reproduced_power
python analysis/ridge_analysis.py data/processed/ml_trace_features.csv --out reproduced_ridge
python analysis/reliability_analysis.py data/processed/trials_clean.csv reproduced_reliability
```

## Unity experiment
Open `unity/` with Unity 6000.6.2f1 and load `Assets/CatheterSpiral/Scenes/SpiralTest.unity`.

The 3D Systems Haptics Direct plug-in is proprietary and not included; install it from 3D Systems. Running the experiment requires the Touch device and its drivers.

## Team
Amirhossein Majidirad (advisor), Tahera Begum, Zia Uddin, Showkath Ali Mohammed, Sara Fatima, Siri Pratyusha Konakanchi. Purdue University Northwest.
