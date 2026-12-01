# Lab Science, Field Kit: Do Elite Fast-Bowling Speed Predictors Hold for Amateurs?

This repository holds the data and code behind the paper above.

## The data

The data are balls bowled at four fast-bowling workshops in India in 2023. Each ball was recorded by a commercial full-body inertial sensor suit worn by the bowler, and the ball speed comes from the FullTrack AI phone app. Bowler identities are replaced by random codes. The files hold no names, dates or capture labels. Each workshop appears by city (Bengaluru, Delhi, Ludhiana, Raipur), and a few small extra capture groups appear as G1, G2 and G3.

## Folder layout

- `data/balls.csv`: one row per suit ball, 490 rows. Columns are four bowler codes (one for each way of counting bowlers in the paper: 44, 52, 43 and 35 bowlers), a session code, the workshop or group, the ball number within the session, the export version, every suit field the analysis uses, and ball speed in km/h (blank where the ball has no matched app speed).
- `data/dictionary.csv`: one row per column with a description, the unit as read, and whether the unit or meaning is confirmed or inferred.
- `data/yield_counts.csv`: file counts for the yield table (block 21), computed once from the raw capture files, which are not released.
- `code/rerun_final.py`: the single analysis script. It reads `data/balls.csv`, runs every block, and writes the results.
- `code/allparams.py`: the data loader and the first screening step, used by `rerun_final.py`.
- `outputs/`: empty until you run the script.
- `supplementary/supplementary_tables.md`: the supplementary tables for the paper.
- `figures/`: the seven paper figures (F1 to F7) as PNG and PDF.
- `requirements.txt`: pinned package versions.

## How to run

The code was tested with Python 3.10.12. From the repository folder:

```
python -m venv venv
source venv/bin/activate      # on Windows: venv\Scripts\activate
pip install -r requirements.txt
python code/rerun_final.py
```

The run takes about 80 seconds on a laptop. It writes every number in the paper to `outputs/`: 41 CSV files, one for each analysis block, and `outputs/results.md`, which gathers all tables in one readable file. The script uses fixed random seeds, so a second run gives identical files. Workshops carry the internal labels BLR001 (Bengaluru), DEL002 (Delhi), LDH001 (Ludhiana) and RAI001 (Raipur) in the output tables.

## Where each result in the paper comes from

After a run, each number in the paper can be found in these files in `outputs/`. `outputs/results.md` holds the same tables in one readable file.

| Paper section | What it shows | Output file(s) |
|---|---|---|
| 3.3, Figure 2 | Data flow from 490 suit rows to 280 balls | `21_Column_completeness.csv`, `21_Yield_by_group.csv` |
| 3.4, Figure 3 | Repeatability of each suit output | `4_Reliability.csv` |
| 3.4, 4.4, Appendix A Table A2 | Results by export version | `30_Export_version.csv` |
| 4.1 | Descriptive figures for the bowlers and balls | `24_Descriptives_for_the_paper.csv` |
| 4.2, 4.3, Appendix A Table A1 | Primary mixed model | `0_Main_model_coefficients.csv` |
| 4.2, Figure 4 | Approach speed against ball speed | `19_Approach_speed_both_measures.csv` |
| 4.2, Figure 4b | Held-out prediction error | `20_Held-out_prediction_baselines.csv` |
| 4.4, Figure 5 | The two example bowlers, ball by ball | `26e_Example_bowlers_ball_by_ball.csv` |
| 4.4, 4.5, Figures 6 and 7 | Order of peak rotation speeds and consistency of order | `17_Sequence.csv`, `17b_Sequence_per_bowler.csv`, `17c_Sequence_groups_per_bowler.csv`, `17d_Group_means_workshop_removed.csv` |
| 4.4, Table S11 | Matched against unmatched balls and other checks | `29_Outside_review_checks.csv` |
| Appendix A | Sensitivity to the approach-speed rule | `25_Approach_speed_rule_sensitivity.csv` |
| Appendix C | Checks on the consistency finding | `27_Review_checks.csv` |
| 5.3, Appendix D, Figure 1b | Approach speed through the delivery | `28_Approach_speed_through_delivery.csv` |
| Appendix E | Number of tests | `22_Test_count.csv` |

## Extra capture groups

`data/balls.csv` holds all 490 suit rows. 463 come from the four workshops and 27 from three small extra capture groups (G1, G2 and G3; the paper calls them "three other capture groups"). None of the 27 has an app speed, so they never enter the analysis; they appear only in the data-flow counts.

## Known limits

- The suit outputs have not been validated against a laboratory motion-capture system.
- Units are inferred from the data, because no file states them. The dictionary marks each one as confirmed or inferred.
- The suit files come in two export versions (earlier for Delhi and Raipur, later for Bengaluru and Ludhiana), and some fields differ between them.

## Licence

The code in `code/` is released under the MIT licence (see `LICENSE`). The data in `data/` are released by the data owner under the Creative Commons Attribution 4.0 International licence, CC BY 4.0 (see `LICENSE-DATA`). To credit the data, cite the paper.
