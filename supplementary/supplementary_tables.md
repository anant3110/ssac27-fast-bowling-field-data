# Supplementary tables for the paper

Supplementary tables for the paper; each table names the output file it comes from. The tables are numbered S1 to S12. Table numbers differ from the draft's earlier labels as follows: S1 was S-B, S2 was Exhibit 5 (checks on the suit's outputs), S3 was S-A, S4 was S-C, S5 was S-E, S6 was S-D, S7 was S-F, S8 was Exhibit 1 or E1 (coaching cues), S9 was Exhibit 8 or E2 (peak rotation speeds) S10 is the full output of the approach-speed analysis in analysis block 28 and S11 holds the checks raised by outside review in analysis block 29 and S12 holds the results by export version in analysis block 30. Text that stood under the tables in the draft's appendix follows the table it explained. Bowler counts: scheme D is the primary count of 44, A is 52, B is 43 and C is 35.

## Table S1. Primary model: between-bowler and within-bowler terms for approach speed, front knee and trunk flexion, under four bowler counts, with the random-slope sensitivity row.

| Term | 44 bowlers, primary | 52 bowlers | 43 bowlers | 35 bowlers | 44 bowlers, random slope for ball order |
|---|---|---|---|---|---|
| Approach speed (jump-stride), between bowlers, km/h per m/s | 19.0 (13.1 to 24.9); p below 0.001 | 19.9 (14.4 to 25.3); p below 0.001 | 19.3 (13.3 to 25.3); p below 0.001 | 17.0 (10.1 to 23.8); p below 0.001 | 20.3 (14.4 to 26.2); p below 0.001 |
| Approach speed (jump-stride), within bowlers, km/h per m/s | 1.3 (-0.7 to 3.3); p 0.21 | 1.4 (-0.7 to 3.4); p 0.19 | 0.0 (-2.1 to 2.2); p 0.97 | 0.4 (-1.9 to 2.6); p 0.75 | 1.2 (-0.8 to 3.2); p 0.24 |
| Front-knee angle, between bowlers, km/h per degree | -0.199 (-0.345 to -0.053); p 0.0076 | -0.213 (-0.355 to -0.072); p 0.0031 | -0.164 (-0.330 to 0.002); p 0.052 | -0.114 (-0.298 to 0.070); p 0.22 | -0.214 (-0.356 to -0.071); p 0.0033 |
| Front-knee angle, within bowlers, km/h per degree | 0.018 (-0.032 to 0.068); p 0.48 | 0.013 (-0.037 to 0.063); p 0.62 | -0.081 (-0.127 to -0.036); p below 0.001 | 0.015 (-0.041 to 0.072); p 0.59 | 0.019 (-0.030 to 0.068); p 0.45 |
| Trunk flexion, between bowlers, km/h per degree | -0.178 (-0.303 to -0.053); p 0.0053 | -0.191 (-0.310 to -0.072); p 0.0017 | -0.169 (-0.295 to -0.042); p 0.0091 | -0.135 (-0.275 to 0.005); p 0.058 | -0.195 (-0.316 to -0.074); p 0.0016 |
| Trunk flexion, within bowlers, km/h per degree | 0.034 (-0.010 to 0.079); p 0.13 | 0.031 (-0.013 to 0.075); p 0.16 | 0.001 (-0.047 to 0.049); p 0.97 | 0.038 (-0.014 to 0.091); p 0.15 | 0.031 (-0.012 to 0.075); p 0.16 |

Note. Ball-level mixed model with a random intercept for each bowler, workshop fixed, ball order and its square, fitted by REML (model M1). n = 280 balls for 44, 52 and 43 bowlers, and 227 balls for 35 bowlers. Intervals are 95%. Source: block 0.

Exclusion rules. Approach speed must lie between 3 and 9 m/s on both of the suit's approach fields. This removes 2 balls, on which the suit recorded approach speeds of 1.65 and 2.74 m/s although the balls were bowled at 112 and 109 km/h. No run-up flight time may exceed 1 second, which we take as a detection error. This removes 7 balls from 6 bowlers, and no bowler is lost. Ball speed must lie between 60 and 160 km/h, which removes none. We fixed these rules before the final run of the analysis, after earlier looks at the data, and we report the main results with and without them.

Bowler counts. The primary count of 44 bowlers merges same-name captures only when they fall on the same day. The sensitivity counts are 52 (every capture kept apart), 43 (all same-name captures merged) and 35 (doubtful names dropped, leaving 227 balls). Every main result is given under all four counts in Tables S3, S1 and S4.

Model and intervals. The primary model is fitted by restricted maximum likelihood, with ball order and its square and workshop as fixed terms; a random-slope version is a sensitivity row (Table S1). In this model the SD of bowlers' own averages is 8.6 km/h. The model shows no clear trend in speed across a session, though sessions of about six balls are too short to show fatigue. Bowler-level Spearman and Pearson correlations carry 95% bootstrap intervals from 5,000 draws over bowlers, with 2,000 draws for peak sizes and 2,000 draws over capture sessions for the order shares. The order code is the suit's letter code, earliest peak first. The chance check simulates 10,000 sets of balls at the pooled hip-first share of 0.625. The shuffle test shuffles balls within workshop 2,000 times and compares agreement between pairs of balls from one session. One Python script produces every number, using statsmodels 0.15.0 and scipy 1.15.3.

## Table S2. Checks on the suit's outputs: how well each output repeats from ball to ball, how often it sits at a limit, whether workshops differ, and whether it was used.

| Output | Single-ball repeatability, ICC(1) | Balls at a limit (of 280) | Differences between workshops | Status |
|---|---|---|---|---|
| Ball speed from the app | 0.89 | None (all 289 matched rows lie within 60 to 160 km/h) | Workshop means not a script output | Usable |
| Peak run-up speed | 0.73 | 2 at the observed extreme | Workshop medians not a script output | Usable |
| Jump-stride speed | 0.70 | 2 at the observed extreme | Workshop medians not a script output | Usable |
| Front-knee angle at front-foot contact | 0.71 | 15 at the cap of 90 (4 bowlers) | None seen: medians 17 to 21 degrees | Usable with a stated caution |
| Trunk flexion change, front-foot contact to release (derived) | 0.73 | Not applicable (derived); release forward bend is at its minimum of 0 on 25 | Raipur median 19.5 degrees against 47, 47.5 and 62 at Bengaluru, Delhi and Ludhiana | Usable with a stated caution |
| Arm peak rotation speed | 0.68 | 2 at the observed extreme | Stops near 1,800 deg/s at Delhi (maximum 1,822) and Raipur (1,793) against 3,155 and 3,063 at Bengaluru and Ludhiana; medians 1,376.5 to 2,679 | Usable with a stated caution |
| Hip peak rotation speed | 0.64 | 2 at the observed extreme | Medians 639 to 829 deg/s across workshops | Usable with a stated caution |
| Back peak rotation speed | 0.37 | 2 at the observed extreme | Medians 699 to 949.5 deg/s across workshops | Usable with a stated caution |
| Shoulder peak rotation speed | 0.52 | 2 at the observed extreme | Medians 687 to 1,161 deg/s; at Delhi the shoulder median is below the back median | Usable with a stated caution |
| Order of peak rotation speed | Not applicable (the order is a category); two balls from one session agree on arm before hip 71.2% of the time against 53.1% when balls are shuffled within workshop | Not applicable | Arm before hip on 27% to 43% of balls across workshops | Usable with a stated caution: repeatable for each bowler; the maker has not documented the time window or the segments |
| Hip-shoulder separation (front-foot contact; back-foot contact) | 0.41; 0.45 | 21 and 20 at the cap of 60 | At the cap on 29% (front-foot contact) and 35% (back-foot contact) of Raipur balls, against 4% and 0% at Bengaluru | Not usable |
| Elbow flexion at release | Not computed in the current outputs | 191 at the cap of 14 (68%) | At the cap at all four workshops (65% to 77% of balls) | Not usable |
| Leading-arm rotation speed; front-thigh speed | Not computed in the current outputs | 2 at the observed extreme | Absent on every ball at Delhi and Raipur; present at Bengaluru and Ludhiana (present on 72.1% of all balls) | Not usable |
| Jump time | Not computed in the current outputs | 35 at 100 ms or less, of which 5 read exactly 0 | The exact zeros fall at Ludhiana (6.7% of its balls) and Raipur (2.1%) | Usable with a stated caution |

Note. n = 280 analysis balls from 44 bowlers; source blocks 4 (repeatability), 12 and 21 (limits and completeness), 17 section d (peak rotation speeds, order) and 24 (medians). ICC(1) is from a mixed model with workshop fixed and a random intercept for each bowler. A limit is a value the output cannot exceed (a cap or a floor) where block 12 lists one; for outputs with no listed limit, the count is the number of balls at the observed minimum or maximum in block 21. These checks show whether an output repeats and sits at a limit; with no laboratory reference at the workshops they cannot show that an output is accurate. Status follows section 3.4 of the draft; the status of hip-shoulder separation follows the verified cue table, and back peak rotation speed follows section 3.4 (see Open facts).

Checks on the suit's outputs. Front-knee angle sits at its cap of 90 on 15 balls, and jump time reads 100 ms or less on 35 balls. Leading-arm speed and front-thigh speed are absent at Delhi and Raipur. The order of peak rotation speeds repeats within a bowler, but its window and segments are undocumented. Laboratories take centre-of-mass speed just before back-foot contact (Worthington, King and Ranson 2013) and rotation about named axes, with peaks taken between front-foot contact and release (Ferdinands, Kersting and Marshall 2013). Read as m/s, our median approach speeds are 5.54 (peak run-up), 5.42 (jump stride), 5.20 (back-foot contact) and 4.68 (front-foot contact). Laboratory centre-of-mass speeds at back-foot contact are 5.76 for elite men and 5.31 for elite women (Felton and colleagues 2019), and about 5.9 for 29 elite men (Bull and colleagues 2026).

## Table S3. Approach speed against ball speed across bowlers: eight versions, the other bowler counts, within each workshop, and leaving one workshop out.

S3.1. All bowlers, four bowler counts. Each cell is the correlation (95% interval); n is the number of bowlers.

| Bowler count (n) | Suit field | Spearman, workshop means removed | Spearman, workshop means kept | Pearson, workshop means removed | Pearson, workshop means kept |
|---|---|---|---|---|---|
| 44 (primary) | Jump-stride speed | 0.69 (0.44 to 0.81) | 0.61 (0.38 to 0.74) | 0.65 (0.49 to 0.76) | 0.59 (0.43 to 0.72) |
| 44 (primary) | Peak run-up speed | 0.65 (0.38 to 0.79) | 0.48 (0.22 to 0.68) | 0.61 (0.43 to 0.75) | 0.48 (0.27 to 0.66) |
| 52 | Jump-stride speed | 0.71 (0.53 to 0.83) | 0.65 (0.48 to 0.77) | 0.68 (0.56 to 0.78) | 0.64 (0.50 to 0.75) |
| 52 | Peak run-up speed | 0.66 (0.46 to 0.79) | 0.53 (0.31 to 0.70) | 0.63 (0.48 to 0.74) | 0.53 (0.35 to 0.68) |
| 43 | Jump-stride speed | 0.70 (0.46 to 0.81) | 0.61 (0.39 to 0.75) | 0.67 (0.54 to 0.79) | 0.61 (0.45 to 0.74) |
| 43 | Peak run-up speed | 0.65 (0.37 to 0.80) | 0.48 (0.20 to 0.69) | 0.61 (0.43 to 0.76) | 0.48 (0.26 to 0.67) |
| 35 | Jump-stride speed | 0.62 (0.31 to 0.79) | 0.54 (0.26 to 0.72) | 0.62 (0.44 to 0.78) | 0.54 (0.36 to 0.71) |
| 35 | Peak run-up speed | 0.55 (0.22 to 0.77) | 0.36 (0.00 to 0.64) | 0.54 (0.30 to 0.75) | 0.38 (0.11 to 0.61) |

Note. n = 44, 52, 43 or 35 bowlers as shown; bowler-level correlations. "Removed" means the workshop mean has been taken off each bowler's mean ball speed and mean approach speed. Bootstrap intervals resample bowlers, 5000 draws. At 44 bowlers all eight p values are below 0.001 except the two peak run-up versions without workshop means removed (p 0.0010 and 0.0010). Source: block 19, section 1.

S3.2. Within each workshop (a single workshop, so removing workshop means changes nothing).

| Workshop (n bowlers) | Suit field | Spearman (95% interval) | Pearson (95% interval) |
|---|---|---|---|
| Bengaluru (23) | Jump-stride speed | 0.69 (0.40 to 0.84) | 0.66 (0.48 to 0.80) |
| Bengaluru (23) | Peak run-up speed | 0.63 (0.28 to 0.82) | 0.60 (0.37 to 0.78) |
| Delhi (5) | Jump-stride speed | -0.50 (-1.00 to 1.00) | -0.07 (-1.00 to 1.00) |
| Delhi (5) | Peak run-up speed | -0.30 (-1.00 to 1.00) | -0.15 (-1.00 to 1.00) |
| Ludhiana (9) | Jump-stride speed | 0.50 (-0.25 to 0.89) | 0.59 (0.20 to 0.92) |
| Ludhiana (9) | Peak run-up speed | 0.58 (-0.12 to 0.90) | 0.61 (0.16 to 0.87) |
| Raipur (7) | Jump-stride speed | 0.75 (-0.06 to 1.00) | 0.81 (-0.16 to 0.97) |
| Raipur (7) | Peak run-up speed | 0.82 (-0.09 to 1.00) | 0.85 (0.25 to 0.98) |

Note. Scheme D (44 bowlers). With 5 to 9 bowlers the intervals are wide, and at Delhi (5 bowlers) the interval covers every possible correlation. Source: block 19, section 2.

S3.3. Leaving one workshop out, scheme D.

| Workshop left out (n bowlers left) | Suit field | Spearman, workshop means removed | Spearman, workshop means kept | Pearson, workshop means removed | Pearson, workshop means kept |
|---|---|---|---|---|---|
| Bengaluru (21) | Jump-stride speed | 0.59 (0.12 to 0.84) | 0.58 (0.15 to 0.78) | 0.62 (0.33 to 0.83) | 0.50 (0.20 to 0.74) |
| Bengaluru (21) | Peak run-up speed | 0.60 (0.12 to 0.84) | 0.31 (-0.19 to 0.71) | 0.62 (0.24 to 0.84) | 0.31 (-0.12 to 0.69) |
| Delhi (39) | Jump-stride speed | 0.70 (0.47 to 0.81) | 0.67 (0.49 to 0.78) | 0.67 (0.52 to 0.78) | 0.66 (0.53 to 0.77) |
| Delhi (39) | Peak run-up speed | 0.67 (0.41 to 0.81) | 0.64 (0.43 to 0.78) | 0.64 (0.45 to 0.77) | 0.61 (0.45 to 0.75) |
| Ludhiana (35) | Jump-stride speed | 0.72 (0.45 to 0.83) | 0.55 (0.28 to 0.73) | 0.66 (0.49 to 0.78) | 0.56 (0.37 to 0.71) |
| Ludhiana (35) | Peak run-up speed | 0.65 (0.36 to 0.81) | 0.47 (0.19 to 0.69) | 0.61 (0.41 to 0.76) | 0.47 (0.24 to 0.67) |
| Raipur (37) | Jump-stride speed | 0.65 (0.40 to 0.81) | 0.60 (0.39 to 0.74) | 0.62 (0.46 to 0.75) | 0.59 (0.43 to 0.74) |
| Raipur (37) | Peak run-up speed | 0.62 (0.30 to 0.78) | 0.42 (0.14 to 0.65) | 0.57 (0.35 to 0.72) | 0.45 (0.21 to 0.64) |

Note. Scheme D. Bootstrap intervals resample bowlers, 5000 draws. Source: block 19, section 3.

## Table S4. Held-out prediction of a bowler's mean ball speed: every baseline, four bowler counts.

| Bowler count (n) | Predictors used | Mean absolute error, km/h | R2 against the full-sample mean | R2 against the leave-one-out grand mean |
|---|---|---|---|---|
| 44 (primary) | Grand mean only | 12.2 | -0.05 | 0.00 |
| 44 (primary) | Workshop only | 11.3 | 0.10 | 0.14 |
| 44 (primary) | Jump-stride speed only | 9.6 | 0.30 | 0.33 |
| 44 (primary) | Peak run-up speed only | 10.5 | 0.17 | 0.21 |
| 44 (primary) | Jump-stride speed and workshop | 8.6 | 0.45 | 0.47 |
| 44 (primary) | Peak run-up speed and workshop | 8.8 | 0.40 | 0.43 |
| 44 (primary) | Jump-stride speed, front knee, trunk flexion and workshop | 8.4 | 0.49 | 0.51 |
| 52 | Grand mean only | 13.0 | -0.04 | 0.00 |
| 52 | Workshop only | 12.1 | 0.07 | 0.11 |
| 52 | Jump-stride speed only | 9.6 | 0.36 | 0.39 |
| 52 | Peak run-up speed only | 10.5 | 0.23 | 0.26 |
| 52 | Jump-stride speed and workshop | 8.9 | 0.48 | 0.50 |
| 52 | Peak run-up speed and workshop | 9.3 | 0.42 | 0.44 |
| 52 | Jump-stride speed, front knee, trunk flexion and workshop | 8.2 | 0.56 | 0.57 |
| 43 | Grand mean only | 12.2 | -0.05 | 0.00 |
| 43 | Workshop only | 11.2 | 0.10 | 0.14 |
| 43 | Jump-stride speed only | 9.3 | 0.32 | 0.35 |
| 43 | Peak run-up speed only | 10.3 | 0.17 | 0.21 |
| 43 | Jump-stride speed and workshop | 8.3 | 0.48 | 0.50 |
| 43 | Peak run-up speed and workshop | 8.6 | 0.42 | 0.44 |
| 43 | Jump-stride speed, front knee, trunk flexion and workshop | 8.3 | 0.48 | 0.51 |
| 35 | Grand mean only | 11.6 | -0.06 | 0.00 |
| 35 | Workshop only | 10.5 | 0.15 | 0.20 |
| 35 | Jump-stride speed only | 9.3 | 0.23 | 0.28 |
| 35 | Peak run-up speed only | 10.3 | 0.06 | 0.11 |
| 35 | Jump-stride speed and workshop | 7.9 | 0.45 | 0.48 |
| 35 | Peak run-up speed and workshop | 8.3 | 0.38 | 0.42 |
| 35 | Jump-stride speed, front knee, trunk flexion and workshop | 8.5 | 0.39 | 0.43 |

Note. Each version leaves one bowler out, fits on the others and predicts that bowler's mean ball speed. The R2 against the full-sample mean is the share of the differences between bowlers' mean speeds that the version removes, measured against a guess of the full-sample mean; it can be below zero. Versions that list workshop include workshop terms, so only the rows named for approach speed alone say what approach speed achieves without workshop. n = 44, 52, 43 or 35 bowlers as shown. Source: block 20.

## Table S5. Approach speed and ball speed across every cut: all 16 cuts for both suit fields, with workshop means removed and kept, and the slope with and without the approach-speed rule.

S5.1. Spearman correlation with ball speed across bowlers (95% interval); n is the number of bowlers.

| Cut | n | Jump-stride, workshop means removed | Jump-stride, workshop means kept | Peak run-up, workshop means removed | Peak run-up, workshop means kept |
|---|---|---|---|---|---|
| Scheme D, all bowlers | 44 | 0.69 (0.44 to 0.81) | 0.61 (0.38 to 0.74) | 0.65 (0.38 to 0.79) | 0.48 (0.22 to 0.68) |
| Scheme A, all bowlers | 52 | 0.71 (0.53 to 0.83) | 0.65 (0.48 to 0.77) | 0.66 (0.46 to 0.79) | 0.53 (0.31 to 0.70) |
| Scheme B, all bowlers | 43 | 0.70 (0.46 to 0.81) | 0.61 (0.39 to 0.75) | 0.65 (0.37 to 0.80) | 0.48 (0.20 to 0.69) |
| Scheme C, all bowlers | 35 | 0.62 (0.31 to 0.79) | 0.54 (0.26 to 0.72) | 0.55 (0.22 to 0.77) | 0.36 (0.00 to 0.64) |
| Scheme D, without workshop BLR001 (Bengaluru) | 21 | 0.59 (0.12 to 0.84) | 0.58 (0.15 to 0.78) | 0.60 (0.12 to 0.84) | 0.31 (-0.19 to 0.71) |
| Scheme D, without workshop DEL002 (Delhi) | 39 | 0.70 (0.47 to 0.81) | 0.67 (0.49 to 0.78) | 0.67 (0.41 to 0.81) | 0.64 (0.43 to 0.78) |
| Scheme D, without workshop LDH001 (Ludhiana) | 35 | 0.72 (0.45 to 0.83) | 0.55 (0.28 to 0.73) | 0.65 (0.36 to 0.81) | 0.47 (0.19 to 0.69) |
| Scheme D, without workshop RAI001 (Raipur) | 37 | 0.65 (0.40 to 0.81) | 0.60 (0.39 to 0.74) | 0.62 (0.30 to 0.78) | 0.42 (0.14 to 0.65) |
| Scheme D, with the approach-speed rule (set P, primary) | 44 | 0.69 (0.46 to 0.81) | 0.61 (0.41 to 0.73) | 0.65 (0.37 to 0.79) | 0.48 (0.21 to 0.68) |
| Scheme A, with the approach-speed rule (set P, primary) | 52 | 0.71 (0.53 to 0.82) | 0.65 (0.48 to 0.76) | 0.66 (0.46 to 0.79) | 0.53 (0.31 to 0.70) |
| Scheme D, rule bound on stride speed lifted (set Q) | 44 | 0.68 (0.43 to 0.80) | 0.59 (0.38 to 0.73) | 0.64 (0.36 to 0.79) | 0.47 (0.21 to 0.67) |
| Scheme A, rule bound on stride speed lifted (set Q) | 53 | 0.67 (0.46 to 0.81) | 0.63 (0.46 to 0.74) | 0.64 (0.40 to 0.78) | 0.51 (0.28 to 0.68) |
| Scheme D, without any exclusion rule (set R) | 44 | 0.64 (0.40 to 0.79) | 0.57 (0.37 to 0.71) | 0.63 (0.35 to 0.79) | 0.47 (0.21 to 0.68) |
| Scheme A, without any exclusion rule (set R) | 53 | 0.63 (0.38 to 0.81) | 0.59 (0.38 to 0.73) | 0.63 (0.41 to 0.77) | 0.50 (0.28 to 0.67) |
| Scheme D, each bowler's fastest ball only | 44 | 0.52 (0.24 to 0.74) | 0.51 (0.26 to 0.69) | 0.55 (0.26 to 0.78) | 0.50 (0.25 to 0.69) |
| Scheme A, each bowler's fastest ball only | 52 | 0.62 (0.39 to 0.78) | 0.59 (0.39 to 0.73) | 0.58 (0.33 to 0.77) | 0.52 (0.29 to 0.70) |
| Lowest of the 16 cuts | n/a | 0.52 | 0.51 | 0.55 | 0.31 |
| Highest of the 16 cuts | n/a | 0.72 | 0.67 | 0.67 | 0.64 |

Note. The 16 cuts are the four bowler counts (scheme D, 44; A, 52; B, 43; C, 35), scheme D with each workshop left out in turn, the approach-speed rule applied (set P, primary), its stride-speed bound lifted (set Q) and no exclusion rule (set R) under schemes D and A, and each bowler's fastest ball only under D and A. The lowest and highest rows give the point estimates only; the cut each comes from is in 27_Review_checks.csv section j, rows 'all cuts'. Intervals are 95% bootstrap intervals over bowlers, 5000 draws. Sets Q and R carry 53 capture IDs under scheme A, one more than the primary set.

S5.2. Slope of ball speed on jump-stride speed (km/h per m/s, 95% interval) with and without the approach-speed rule.

| Ball set | Bowler count | Balls | Ball-level model, between bowlers | Bowler-level regression with workshop |
|---|---|---|---|---|
| P: rule applied (primary) | 44 (scheme D) | 280 | 19.0 (13.1 to 24.9) | 18.1 (11.2 to 25.0) |
| Q: stride-speed bound lifted | 44 (scheme D) | 281 | 18.0 (12.1 to 23.9) | 17.0 (10.1 to 23.9) |
| R: no exclusion rule | 44 (scheme D) | 289 | 18.0 (11.9 to 24.2) | 16.8 (9.6 to 23.9) |
| P: rule applied (primary) | 52 (scheme A) | 280 | 19.9 (14.4 to 25.3) | 20.3 (13.9 to 26.7) |
| Q: stride-speed bound lifted | 53 (scheme A) | 281 | 12.2 (7.2 to 17.3) | 11.3 (5.6 to 17.1) |
| R: no exclusion rule | 53 (scheme A) | 289 | 11.1 (6.0 to 16.2) | 10.2 (4.4 to 15.9) |

Note. The ball-level model is the primary model of Table S1 (random intercept per bowler, workshop fixed, ball order and its square, REML), and the slope shown is the between-bowler term. The bowler-level regression regresses each bowler's mean ball speed on mean jump-stride speed with workshop terms. Source: 25_Approach_speed_rule_sensitivity.csv, section c (jump_b rows) and section d, with the ball counts from 25c_Ball_sets.csv. Cuts in S5.1 come from 27_Review_checks.csv section j.

Sensitivity of the approach-speed result. Without the approach-speed rule, the slope is 18.0 km/h per m/s under the primary bowler count, against 19.0 with it, and the correlation is 0.64 to 0.68 under the two bowler counts examined. Under capture IDs, the ball read at 2.74 m/s was a bowler by itself with very high influence, which is why the accepted abstract reported a slope of 11.1. Across every cut (four bowler counts, each workshop left out, each bowler's fastest ball only, with and without the rule), the jump-stride correlation with workshop means removed runs from 0.52 to 0.72. Peak run-up speed is less stable when workshop differences are kept, falling to 0.31 without Bengaluru. At Delhi the five bowlers give a negative correlation with an interval that covers every possible value, so that workshop is uninformative alone. Within a bowler, the approach-speed term has p = 0.213 under the primary count, and p values of 0.19, 0.97 and 0.75 under the other three. For the front knee, p = 0.008 under the primary count, 0.003 with 52 capture IDs, 0.05 with all same-name captures merged and 0.22 with doubtful names dropped. For trunk flexion, p = 0.005. Held-out errors for every baseline are in Table S4: 12.2 km/h from the overall mean, 9.6 from approach speed alone and 8.4 with front knee and trunk flexion added to approach speed and workshop. Tables S3 and S5 give every cut.

## Table S6. Expected share of balls for each step of the sequence, by source and kind of measure.

| Source and skill group | Quantity timed | Window | Pair compared (step of the suit's sequence) | Share between bowlers, % | Share per ball, % |
|---|---|---|---|---|---|
| Ferdinands, Kersting and Marshall 2013, skilled bowlers (34, one ball each) | Rotational kinetic energy | Front-foot contact to release | Pelvis before thorax (hip before back) | 100.0 (printed spread read as SD); 78.1 (as SE, n = 34); 94.3 (as 95% half-width, n = 34) | Not available (one ball per bowler) |
| Ferdinands, Kersting and Marshall 2013, skilled bowlers (34, one ball each) | Rotational kinetic energy | Front-foot contact to release | Thorax before upper arm (back before arm) | 100.0 (printed spread read as SD); 99.9 (as SE, n = 34); 100.0 (as 95% half-width, n = 34) | Not available (one ball per bowler) |
| Ferdinands, Kersting and Marshall 2013, skilled bowlers (34, one ball each) | Rotational kinetic energy | Front-foot contact to release | Pelvis before upper arm (hip before arm) | 100.0 (printed spread read as SD); 99.9 (as SE, n = 34); 100.0 (as 95% half-width, n = 34) | Not available (one ball per bowler) |
| Middleton 2011 thesis, amateurs (15) | Segment rotation speed (pelvis and thorax forward rotation) | Back-foot impact to release | Pelvis before thorax (hip before back) | 70.0 | 68.2 |
| Middleton 2011 thesis, amateurs (15) | Joint rotation speed (shoulder internal rotation) | Back-foot impact to release | Pelvis before shoulder internal rotation (hip before arm, arm taken as this joint) | 63.4 | 61.5 |
| Middleton 2011 thesis, amateurs (15) | Joint rotation speed (elbow extension) | Back-foot impact to release | Pelvis before elbow extension (hip before arm, arm taken as this joint) | 38.5 | 39.4 |
| Middleton 2011 thesis, amateurs (15) | Joint rotation speed (elbow pronation) | Back-foot impact to release | Pelvis before elbow pronation (hip before arm, arm taken as this joint) | 99.6 | Not tabled in the thesis, so not computed |
| Middleton 2011 thesis, amateurs (15) | Joint rotation speed (wrist flexion) | Back-foot impact to release | Pelvis before wrist flexion (hip before arm, arm taken as this joint) | 99.8 | 99.3 |
| Middleton 2011 thesis, high-performance bowlers (15) | Segment rotation speed (pelvis and thorax forward rotation) | Back-foot impact to release | Pelvis before thorax (hip before back) | 69.7 | 65.3 |
| Middleton 2011 thesis, high-performance bowlers (15) | Joint rotation speed (shoulder internal rotation) | Back-foot impact to release | Pelvis before shoulder internal rotation (hip before arm, arm taken as this joint) | 34.9 | 39.0 |
| Middleton 2011 thesis, high-performance bowlers (15) | Joint rotation speed (elbow extension) | Back-foot impact to release | Pelvis before elbow extension (hip before arm, arm taken as this joint) | 14.0 | 16.7 |
| Middleton 2011 thesis, high-performance bowlers (15) | Joint rotation speed (elbow pronation) | Back-foot impact to release | Pelvis before elbow pronation (hip before arm, arm taken as this joint) | 97.1 | Not tabled in the thesis, so not computed |
| Middleton 2011 thesis, high-performance bowlers (15) | Joint rotation speed (wrist flexion) | Back-foot impact to release | Pelvis before wrist flexion (hip before arm, arm taken as this joint) | 99.9 | 99.5 |
| Middleton 2011 thesis, amateurs (15) | Joint-centre linear speed | Back-foot impact to release | Hip joint centre before wrist joint centre (hip before arm, arm taken as this joint) | 100.00 | Not computed in the script |
| Middleton 2011 thesis, amateurs (15) | Joint-centre linear speed | Back-foot impact to release | Hip joint centre before elbow joint centre (hip before arm, arm taken as this joint) | 99.98 | Not computed in the script |

Note. Each share is the authors' estimate of how often the first named segment or joint would peak before the second, taking each timing as normal and independent, from published group means and spreads. No cricket study counted individual bowlers or balls. Per-ball shares add the within-bowler spread of timing (Middleton 2011, thesis Table 7.4) to the between-bowler spread (Table 5.4). Ferdinands, Kersting and Marshall print one spread without saying what it is, so it is read three ways. Middleton times the angular velocity of single joints about one axis, and no thesis row is whole upper-arm rotation speed, which is what the suit's arm value appears to report. Shares of 99.95 or more are shown to two decimals. Source: 17_Sequence.csv section j (expected shares, authors' estimates) for Ferdinands and for the joint-centre rows; 27_Review_checks.csv section h (expected shares from the Middleton 2011 thesis angular-velocity timings) for the thesis rotation rows.

Table S6 gives, for each step of the order, our estimate of how often the first segment should peak before the second. Each estimate takes the published timings as normal and independent and uses the group means and spreads, since no cricket study counted individual bowlers or balls. For skilled bowlers, on a whole-arm measure, the pelvis and the thorax each peak before the upper arm on nearly every ball (Ferdinands, Kersting and Marshall 2013). Hip before back is expected on about 70% of balls or more in amateurs and in skilled bowlers, and on 65% to 68% at the low end if the spread within a bowler is added (Middleton 2011). For amateurs the thesis times single arm joints only. Shoulder internal rotation would put the pelvis first on about 62% of balls, and the other joints give anything from about 40% to nearly all. Ferdinands, Kersting and Marshall print one spread without saying what it is, so Table S6 reads it three ways.

## Table S7. Checks on the consistency finding: partial correlations, groups by workshop, peak sizes, bowlers whose order changes, minority-order balls, agreement across sessions and classification from the first balls.

Each cell gives the primary scheme (D, 44 bowlers) and then the same quantity under schemes A (52 capture IDs), B (43) and C (35, doubtful names dropped). Consistency (C1) is the larger of a bowler's shares of balls with hip first and with arm first, for bowlers with four or more balls (40 under D).

S7.1. Partial Spearman correlation of C1 with bowler mean ball speed, with the controls shown (section a).

| Controls | Scheme D (primary) | Scheme A | Scheme B | Scheme C |
|---|---|---|---|---|
| (i) workshop and number of balls | 0.46 (0.17 to 0.72); p 0.004; n 40 | 0.43 (0.10 to 0.73); p 0.012; n 38 | 0.45 (0.13 to 0.73); p 0.007; n 39 | 0.47 (0.15 to 0.76); p 0.013; n 32 |
| (ii) workshop, number of balls and jump-stride approach speed | 0.37 (0.03 to 0.66); p 0.028; n 40 | 0.33 (-0.04 to 0.66); p 0.064; n 38 | 0.36 (-0.02 to 0.67); p 0.036; n 39 | 0.38 (-0.06 to 0.72); p 0.050; n 32 |
| (iii) workshop, number of balls and peak run-up speed (instead of jump-stride) | 0.32 (-0.05 to 0.65); p 0.061; n 40 | 0.29 (-0.08 to 0.65); p 0.102; n 38 | 0.31 (-0.07 to 0.65); p 0.075; n 39 | 0.34 (-0.11 to 0.73); p 0.082; n 32 |
| (iv) workshop, number of balls, jump-stride approach speed, hip peak size and arm peak size (bowler medians) | 0.34 (-0.04 to 0.67); p 0.052; n 40 | 0.30 (-0.09 to 0.66); p 0.096; n 38 | 0.34 (-0.09 to 0.67); p 0.058; n 39 | 0.36 (-0.13 to 0.74); p 0.077; n 32 |

S7.2. Bowlers by workshop and the two-group correlation (section b). Counts are bowlers with four or more balls; the last two rows are Spearman correlations of C1 with workshop-centred ball speed.

| Check | Scheme D (primary) | Scheme A | Scheme B | Scheme C |
|---|---|---|---|---|
| Bowlers with 4 or more balls, workshop BLR001 (Bengaluru) | 22 | 20 | 21 | 14 |
| Bowlers always hip first, workshop BLR001 (Bengaluru) | 6 | 6 | 6 | 5 |
| Bowlers always arm first, workshop BLR001 (Bengaluru) | 1 | 0 | 1 | 0 |
| Bowlers whose order changes, workshop BLR001 (Bengaluru) | 15 | 14 | 14 | 9 |
| Bowlers with 4 or more balls, workshop LDH001 (Ludhiana) | 9 | 9 | 9 | 9 |
| Bowlers always hip first, workshop LDH001 (Ludhiana) | 5 | 5 | 5 | 5 |
| Bowlers always arm first, workshop LDH001 (Ludhiana) | 1 | 1 | 1 | 1 |
| Bowlers whose order changes, workshop LDH001 (Ludhiana) | 3 | 3 | 3 | 3 |
| Bowlers with 4 or more balls, workshop RAI001 (Raipur) | 5 | 5 | 5 | 5 |
| Bowlers always hip first, workshop RAI001 (Raipur) | 1 | 1 | 1 | 1 |
| Bowlers always arm first, workshop RAI001 (Raipur) | 1 | 1 | 1 | 1 |
| Bowlers whose order changes, workshop RAI001 (Raipur) | 3 | 3 | 3 | 3 |
| Bowlers with 4 or more balls, workshop DEL002 (Delhi) | 4 | 4 | 4 | 4 |
| Bowlers always hip first, workshop DEL002 (Delhi) | 1 | 1 | 1 | 1 |
| Bowlers always arm first, workshop DEL002 (Delhi) | 0 | 0 | 0 | 0 |
| Bowlers whose order changes, workshop DEL002 (Delhi) | 3 | 3 | 3 | 3 |
| Bowlers with 4 or more balls, all workshops | 40 | 38 | 39 | 32 |
| Bowlers always hip first, all workshops | 13 | 13 | 13 | 12 |
| Bowlers always arm first, all workshops | 3 | 2 | 3 | 2 |
| Bowlers whose order changes, all workshops | 24 | 23 | 23 | 18 |
| Spearman correlation of C1 with ball speed (workshop-centred), Bengaluru and Ludhiana only | 0.56 (0.18 to 0.81); p below 0.001; n 31 | 0.54 (0.17 to 0.82); p 0.003; n 29 | 0.53 (0.14 to 0.80); p 0.003; n 30 | 0.56 (0.18 to 0.86); p 0.006; n 23 |
| Spearman correlation of C1 with ball speed (workshop-centred), Raipur and Delhi only | 0.18 (-0.79 to 0.85); p 0.651; n 9 | 0.18 (-0.74 to 0.86); p 0.651; n 9 | 0.18 (-0.81 to 0.84); p 0.651; n 9 | 0.18 (-0.75 to 0.84); p 0.651; n 9 |

S7.3. Spearman correlation of C1 with bowler median peak size, workshop-centred (section c).

| Check | Scheme D (primary) | Scheme A | Scheme B | Scheme C |
|---|---|---|---|---|
| Bowler median arm peak size, all bowlers (workshop-centred) | 0.27 (-0.05 to 0.56); p 0.097; n 40 | 0.22 (-0.11 to 0.54); p 0.191; n 38 | 0.30 (-0.03 to 0.60); p 0.061; n 39 | 0.37 (-0.02 to 0.68); p 0.038; n 32 |
| Bowler median hip peak size, all bowlers (workshop-centred) | 0.25 (-0.07 to 0.53); p 0.118; n 40 | 0.20 (-0.11 to 0.49); p 0.234; n 38 | 0.23 (-0.09 to 0.52); p 0.165; n 39 | 0.11 (-0.26 to 0.47); p 0.532; n 32 |
| Bowler median arm peak size, Bengaluru and Ludhiana only (workshop-centred) | 0.32 (-0.05 to 0.58); p 0.077; n 31 | 0.27 (-0.11 to 0.58); p 0.155; n 29 | 0.37 (0.01 to 0.64); p 0.042; n 30 | 0.45 (-0.01 to 0.74); p 0.031; n 23 |
| Bowler median hip peak size, Bengaluru and Ludhiana only (workshop-centred) | 0.32 (-0.05 to 0.61); p 0.082; n 31 | 0.27 (-0.10 to 0.59); p 0.163; n 29 | 0.29 (-0.08 to 0.61); p 0.125; n 30 | 0.18 (-0.27 to 0.60); p 0.410; n 23 |

S7.4. Spearman correlation of C1 with ball speed among bowlers whose order changes (section d).

| Check | Scheme D (primary) | Scheme A | Scheme B | Scheme C |
|---|---|---|---|---|
| Bowlers whose order changes, centred | 0.25 (-0.22 to 0.64); p 0.233; n 24 | 0.31 (-0.20 to 0.70); p 0.149; n 23 | 0.22 (-0.27 to 0.62); p 0.324; n 23 | 0.45 (-0.14 to 0.83); p 0.062; n 18 |
| Bowlers whose order changes, uncentred | 0.03 (-0.42 to 0.47); p 0.900; n 24 | 0.02 (-0.42 to 0.47); p 0.942; n 23 | -0.04 (-0.48 to 0.43); p 0.864; n 23 | 0.04 (-0.47 to 0.56); p 0.863; n 18 |
| Bowlers whose order changes, both C1 and speed centred over all bowlers with 4 or more balls, then restricted to the bowlers whose order changes | 0.27 (-0.15 to 0.62); p 0.196; n 24 | 0.33 (-0.10 to 0.67); p 0.122; n 23 | 0.26 (-0.16 to 0.62); p 0.236; n 23 | 0.46 (0.01 to 0.75); p 0.053; n 18 |
| Bowlers whose order changes, C1 raw, speed centred over all bowlers with 4 or more balls (mixed convention) | 0.18 (-0.23 to 0.55); p 0.394; n 24 | 0.17 (-0.27 to 0.58); p 0.425; n 23 | 0.17 (-0.26 to 0.56); p 0.449; n 23 | 0.29 (-0.22 to 0.72); p 0.246; n 18 |

S7.5. Speed of minority-order balls against majority-order balls within bowlers, km/h (section e).

| Check | Scheme D (primary) | Scheme A | Scheme B | Scheme C |
|---|---|---|---|---|
| Bowlers with 4 or more balls: mean ball speed difference, minority-order minus majority-order balls (km/h), each ball taken from its bowler's own mean, pooled over balls | 0.1 (-1.6 to 1.9); n 144 | 0.0 (-1.8 to 2.1); n 130 | -0.1 (-1.7 to 1.7); n 144 | -0.2 (-2.5 to 2.3); n 108 |
| Bowlers with 4 or more balls: same difference, averaged over bowlers (each bowler's minority mean minus majority mean, equal weight per bowler) (km/h) | 0.3 (-1.9 to 2.3); n 144 | 0.2 (-2.1 to 2.5); n 130 | 0.1 (-2.2 to 2.2); n 144 | -0.1 (-3.2 to 2.8); n 108 |
| Bowlers with 4 or more balls: mean deviation of minority-order balls from the bowler's own mean (km/h) | 0.1 (-1.1 to 1.5); n 36 | 0.0 (-1.3 to 1.6); n 31 | -0.1 (-1.3 to 1.3); n 36 | -0.2 (-1.9 to 1.8); n 24 |
| Bowlers with 4 or more balls: number of balls (n) and bowlers | 144 balls, 19 bowlers | 130 balls, 17 bowlers | 144 balls, 18 bowlers | 108 balls, 13 bowlers |
| All bowlers with balls in both orders, any number of balls: mean ball speed difference, minority-order minus majority-order balls (km/h), each ball taken from its bowler's own mean, pooled over balls | 0.1 (-1.5 to 1.9); n 150 | -0.1 (-1.8 to 1.9); n 139 | -0.1 (-1.7 to 1.7); n 150 | -0.2 (-2.4 to 2.2); n 114 |
| All bowlers with balls in both orders, any number of balls: number of balls (n) and bowlers | 150 balls, 21 bowlers | 139 balls, 20 bowlers | 150 balls, 20 bowlers | 114 balls, 15 bowlers |

S7.6. Agreement of the hip-before-arm order for pairs of balls from different sessions and from one session (section f). Shares are shares of pairs; shuffled baselines give the mean and the 2.5th to 97.5th percentile of the shuffles.

| Check | Scheme D (primary) | Scheme A | Scheme B | Scheme C |
|---|---|---|---|---|
| Bowlers with more than one capture session | 9 | 3 | 10 | 3 |
| Agreement of pairs from different sessions (share of pairs with the same order of hip and arm) | 0.79; 87 pairs | 0.81; 32 pairs | 0.71; 129 pairs | 0.81; 32 pairs |
| Agreement of pairs within one session, same bowlers | 0.79; 87 pairs | 0.85; 47 pairs | 0.69; 123 pairs | 0.85; 47 pairs |
| Agreement of pairs within one session, all bowlers | 0.71; 775 pairs | 0.71; 775 pairs | 0.71; 775 pairs | 0.73; 689 pairs |
| Shuffled baseline for different-session agreement: mean (lo and hi = 2.5th and 97.5th percentile of shuffles) | 0.55 (0.41 to 0.67); n 87 | 0.58 (0.31 to 0.81); n 32 | 0.54 (0.44 to 0.64); n 129 | 0.58 (0.31 to 0.81); n 32 |
| Permutation p for different-session agreement (share of shuffles at or above observed) | p below 0.001 | p 0.034 | p 0.001 | p 0.033 |
| Shuffled baseline for within-session agreement of the same bowlers: mean (lo and hi = 2.5th and 97.5th percentile) | 0.56 (0.45 to 0.71); n 87 | 0.59 (0.45 to 0.83); n 47 | 0.55 (0.46 to 0.67); n 123 | 0.59 (0.45 to 0.83); n 47 |

S7.7. Share of bowlers whose group from the first k balls equals their group from all balls (section g).

| Check | Scheme D (primary) | Scheme A | Scheme B | Scheme C |
|---|---|---|---|---|
| k = 3: share of bowlers with at least 5 balls whose group from the first 3 balls equals the group from all balls | 72% of 36 bowlers | 72% of 32 bowlers | 71% of 35 bowlers | 75% of 28 bowlers |
| k = 4: share of bowlers with at least 6 balls whose group from the first 4 balls equals the group from all balls | 86% of 29 bowlers | 85% of 27 bowlers | 86% of 28 bowlers | 88% of 24 bowlers |
| k = 5: share of bowlers with at least 7 balls whose group from the first 5 balls equals the group from all balls | 82% of 17 bowlers | 80% of 15 bowlers | 82% of 17 bowlers | 79% of 14 bowlers |
| k = 6: share of bowlers with at least 8 balls whose group from the first 6 balls equals the group from all balls | 80% of 10 bowlers | 78% of 9 bowlers | 82% of 11 bowlers | 78% of 9 bowlers |
| k = 8: share of bowlers with at least 10 balls whose group from the first 8 balls equals the group from all balls | 80% of 5 bowlers | 80% of 5 bowlers | 83% of 6 bowlers | 80% of 5 bowlers |

Note. Source: 27_Review_checks.csv, sections a to g, schemes D, A, B and C. Intervals are 95% bootstrap intervals over bowlers, 5000 draws, as stated in the CSV notes. Where a count is shown, n is the number of bowlers or pairs named in the row. Scheme C drops doubtful names, so it has fewer bowlers and balls than the others. Section g counts bowlers with at least k + 2 balls, so its denominators are smaller than the 40 bowlers with four or more balls, and the share classified the same from the first four balls among all 40 bowlers is 35 of 40 (17_Sequence.csv section i, row (e)).

Table S7 gives each check under all four bowler counts. The 16 bowlers whose hip and arm order was the same on every ball are 10.8 km/h faster than the 24 whose order changes (3.2 to 18.1). After allowing for approach speed the difference is 5.1 km/h and no longer clear (-1.1 to 11.0). With approach speed held fixed the correlation is 0.37 (p = 0.03). With peak sizes held fixed as well it is 0.34 (-0.04 to 0.67). Among the 24 bowlers whose order changes, consistency relates to ball speed at 0.25 (-0.22 to 0.64). A bowler's balls in the less usual order differ from that bowler's other balls by 0.1 km/h (-1.6 to 1.9). Of the 10 fastest bowlers relative to their workshop, 6 come from the 13 always hip first (p = 0.04). Ranked on raw speed, it is 5 of the 10 (p = 0.17). Ball-to-ball variation in the size of the peaks shows no relation to ball speed. Classifying bowlers from their first four balls agrees with the full record for 35 of 40 bowlers.

## Table S8. Eight coaching cues from one 2010 coaching book, how laboratory research has measured each one and what it found, and what the sensor suit outputs for it.

| Phase | Coach's cue (Woolmer, Noakes and Moffett 2010, printed page) | Laboratory research: measure, independent samples and direction | Suit output | Status of that output |
|---|---|---|---|---|
| Run-up | Pace is reached three or four strides before delivery; "momentum comes entirely from your approach" (p. 9, 15) | Approach speed, or centre-of-mass speed before back-foot contact. 11 independent samples: positive in all 11, p below 0.05 in 7; weaker in amateur and narrow-range samples | Peak run-up speed; jump-stride speed | Usable (single-ball repeatability 0.73 and 0.70) |
| Run-up | Rhythm is the base of pace (p. 20, 37, 54) | Not measured against ball speed in any study in our library (0 samples) | Unevenness of stride-length build over the last six strides (derived; outside the main analysis) | Usable with a stated caution (repeatability not computed) |
| Back-foot contact | A strong, sudden hip rotation in a side-on action; a mixed action, with hips and shoulders turning opposite ways, is dangerous (p. 10 to 12) | Alignment, rotation speed and separation of shoulders and pelvis. Hip turn: 9 samples, about half find one significant link and none finds the same one. Mixed action (counter-rotation, separation): 9 samples, 3 find one significant link, separation mostly null | Hip and shoulder angles; peak hip rotation speed; hip-shoulder separation | Angles and hip rotation speed: usable with a stated caution. Hip-shoulder separation: not usable (repeatability 0.41 and 0.45) |
| Front-foot contact | Head over "a braced and straightened front leg" (p. 9, 10) | Front-knee angle at contact and at release. 14 samples. A straighter knee went with more speed at release in 5 of 10 samples and at contact in 3 of 12 | Front-knee angle at contact (not at release); knee collapse | Usable with a stated caution (contact only; at its cap of 90 degrees on 15 of 280 balls) |
| Delivery | "Keep your shoulder and arm as high, and your body as vertical, as possible"; a tall delivery (p. 10) | Trunk forward and lateral flexion, an indirect match for a vertical body. Forward flexion: 5 samples, 1 positive (inside a multi-variable model), 4 not significant | Trunk flexion from front-foot contact to release (derived from whole-trunk forward bend); lateral bend | Forward-flexion change: usable with a stated caution (repeatability 0.73; one workshop reads differently). Lateral release angle: not usable (repeatability 0.39) |
| Delivery | Throwing begins in the lower body and the trunk, with the upper arm completing the action (p. 27) | Order and timing of segment peaks. 2 samples tested against ball speed: timing weakly related, size of peaks strongly. 3 more describe the order only. None counted individual bowlers or balls | Order of peak rotation speed of hip, back, shoulder and arm | Usable with a stated caution: repeatable for each bowler; the maker has not documented the time window or the segments |
| Arm | The arm must go over quickly (p. 48) | Arm-segment or upper-arm rotation speed. 3 samples, related to ball speed by size of the peak in 2 | Peak bowling-arm rotation speed | Usable with a stated caution (repeatability 0.68; stops near 1,800 deg/s at two workshops) |
| Release | A bent elbow adds pace; straightening beyond 15 degrees is a throw (p. 25, 26) | Elbow flexion or extension near release. 2 modelling studies and 1 correlational null; no study reports a correlation of elbow flexion at release with ball speed | Elbow flexion at release | Not usable (at its cap of 14 degrees on 191 of 280 balls) |

Note. Laboratory counts are independent samples of bowlers, with papers that share a sample counted once. Suit statuses use the 280 analysis balls from 44 amateur bowlers at four workshops (blocks 4, 12, 17 and 21 of the analysis script) and match section 3.4 of the draft. The 2010 coaching book cites no study of ball speed for these cues (for the elbow cue it cites a calculation by Marshall and Ferdinands 2003, which we hold only second-hand); laboratory samples were mostly skilled men. Words in quotation marks are the book's; other cues are close paraphrases of the book's text. Page numbers are the printed pages of the book. Cues for head position, grip, looseness and strength, and height and build have no suit output and are left out; laboratory work exists on strength and sprint tests (5 papers, 6 samples, positive where found) and on body size (8 samples; arm or limb length positive in 3 of 5).

Table S8 sets eight coaching cues from one coaching book (Woolmer, Noakes and Moffett 2010) beside how laboratory research has measured each one, what it found and what the suit outputs for it.

## Table S9. Peak rotation speeds of the suit's four segments on 280 balls, set beside the nearest published values, with how each relates to ball speed across bowlers.

| Segment | Suit median, 280 balls (5th to 95th percentile), deg/s | Nearest published value, sample and method | Relation to ball speed across 44 bowlers, workshop means removed: Spearman (95% interval) | p; q | Adds beyond approach speed (p) |
|---|---|---|---|---|---|
| Hip | 756.5 (502 to 1,216) | Pelvis forward rotation: 593 deg/s in amateurs and 682 in high-performance bowlers (Middleton 2011 thesis, 15 and 15 bowlers; one axis, 20 Hz filter, group means; p. 95) | 0.41 (0.14 to 0.65) | p 0.0059; q 0.036 | p 0.24 |
| Back | 799 (487 to 1,357) | Thorax rotation: 553 deg/s in amateurs and 612 in high-performance bowlers (same thesis, same method) | 0.30 (-0.02 to 0.56) | p 0.049; q 0.078 | p 0.40 |
| Shoulder | 1,097 (528 to 1,769) | No published equivalent | 0.39 (0.08 to 0.65) | p 0.0091; q 0.036 | p 0.29 |
| Arm | 2,224 (1,181 to 3,040) | Upper-arm angular velocity 40.6 rad/s, about 2,330 deg/s (40.6 x 180 / pi), in 9 university bowlers (Glazier, Paradisis and Cooper 2000); the instant and whether it is a peak are not stated | 0.34 (0.03 to 0.59) | p 0.024; q 0.063 | p 0.36 |

Note. Suit medians are on 280 balls (block 24); correlations are on the 44 bowler means with workshop means removed, bootstrap intervals over bowlers (2000 draws), q from the Benjamini-Hochberg correction across 8 related tests (block 17 section d). Caution on method: the suit's units are inferred (deg/s), and the maker has not documented the axis, time window, sampling rate or the body segments behind the four values; the published values are group means about one axis between stated events, so agreement in size is all that can be read from the comparison, and it says nothing about accuracy. The pooled arm median is pulled down by Delhi (median 1,653.5) and Raipur (1,376.5), where the arm value stops near 1,800, against 2,679 and 2,451 at Bengaluru and Ludhiana. Glazier and colleagues' value is converted here from rad/s by multiplying by 180 / pi (57.3).

Table S9 gives the suit's peak rotation speeds on 280 balls beside the nearest published values (Middleton 2011; Glazier, Paradisis and Cooper 2000), with how each relates to ball speed across bowlers.

## Table S10. Approach speed through the delivery, full output of analysis block 28 (all parts, all four bowler counts and the published comparison values)

| Part | Bowler count (scheme) | Measure | n | Estimate | Low | High | p |
|---|---|---|---|---|---|---|---|
| medians and interquartile ranges | D | peak run-up speed (m/s), per ball: median and interquartile range | 280 | 5.535 | 5.230 | 5.930 |  |
| medians and interquartile ranges | D | peak run-up speed (m/s), per bowler mean: median and interquartile range | 44 | 5.558 | 5.244 | 5.924 |  |
| medians and interquartile ranges | D | jump stride speed (m/s), per ball: median and interquartile range | 280 | 5.415 | 5.057 | 5.842 |  |
| medians and interquartile ranges | D | jump stride speed (m/s), per bowler mean: median and interquartile range | 44 | 5.453 | 5.108 | 5.852 |  |
| medians and interquartile ranges | D | back-foot contact speed (m/s), per ball: median and interquartile range | 280 | 5.200 | 4.720 | 5.570 |  |
| medians and interquartile ranges | D | back-foot contact speed (m/s), per bowler mean: median and interquartile range | 44 | 5.286 | 4.866 | 5.560 |  |
| medians and interquartile ranges | D | front-foot contact speed (m/s), per ball: median and interquartile range | 280 | 4.680 | 4.248 | 5.070 |  |
| medians and interquartile ranges | D | front-foot contact speed (m/s), per bowler mean: median and interquartile range | 44 | 4.711 | 4.303 | 5.075 |  |
| medians and interquartile ranges | D | change peak run-up to jump stride (m/s, later minus earlier; a drop is a negative change), per ball | 280 | -0.130 | -0.302 | 0.050 |  |
| medians and interquartile ranges | D | change peak run-up to jump stride (m/s, later minus earlier), per bowler mean | 44 | -0.163 | -0.260 | 0.016 |  |
| medians and interquartile ranges | D | change jump stride to back-foot contact (m/s, later minus earlier; a drop is a negative change), per ball | 280 | -0.250 | -0.380 | -0.070 |  |
| medians and interquartile ranges | D | change jump stride to back-foot contact (m/s, later minus earlier), per bowler mean | 44 | -0.202 | -0.327 | -0.121 |  |
| medians and interquartile ranges | D | change back-foot contact to front-foot contact (m/s, later minus earlier; a drop is a negative change), per ball | 280 | -0.480 | -0.633 | -0.350 |  |
| medians and interquartile ranges | D | change back-foot contact to front-foot contact (m/s, later minus earlier), per bowler mean | 44 | -0.477 | -0.594 | -0.374 |  |
| medians and interquartile ranges | A | peak run-up speed (m/s), per ball: median and interquartile range | 280 | 5.535 | 5.230 | 5.930 |  |
| medians and interquartile ranges | A | peak run-up speed (m/s), per bowler mean: median and interquartile range | 52 | 5.625 | 5.244 | 5.955 |  |
| medians and interquartile ranges | A | jump stride speed (m/s), per ball: median and interquartile range | 280 | 5.415 | 5.057 | 5.842 |  |
| medians and interquartile ranges | A | jump stride speed (m/s), per bowler mean: median and interquartile range | 52 | 5.471 | 5.124 | 5.903 |  |
| medians and interquartile ranges | A | back-foot contact speed (m/s), per ball: median and interquartile range | 280 | 5.200 | 4.720 | 5.570 |  |
| medians and interquartile ranges | A | back-foot contact speed (m/s), per bowler mean: median and interquartile range | 52 | 5.287 | 4.892 | 5.564 |  |
| medians and interquartile ranges | A | front-foot contact speed (m/s), per ball: median and interquartile range | 280 | 4.680 | 4.248 | 5.070 |  |
| medians and interquartile ranges | A | front-foot contact speed (m/s), per bowler mean: median and interquartile range | 52 | 4.806 | 4.318 | 5.064 |  |
| medians and interquartile ranges | A | change peak run-up to jump stride (m/s, later minus earlier; a drop is a negative change), per ball | 280 | -0.130 | -0.302 | 0.050 |  |
| medians and interquartile ranges | A | change peak run-up to jump stride (m/s, later minus earlier), per bowler mean | 52 | -0.167 | -0.287 | 0.028 |  |
| medians and interquartile ranges | A | change jump stride to back-foot contact (m/s, later minus earlier; a drop is a negative change), per ball | 280 | -0.250 | -0.380 | -0.070 |  |
| medians and interquartile ranges | A | change jump stride to back-foot contact (m/s, later minus earlier), per bowler mean | 52 | -0.243 | -0.343 | -0.108 |  |
| medians and interquartile ranges | A | change back-foot contact to front-foot contact (m/s, later minus earlier; a drop is a negative change), per ball | 280 | -0.480 | -0.633 | -0.350 |  |
| medians and interquartile ranges | A | change back-foot contact to front-foot contact (m/s, later minus earlier), per bowler mean | 52 | -0.502 | -0.594 | -0.374 |  |
| medians and interquartile ranges | B | peak run-up speed (m/s), per ball: median and interquartile range | 280 | 5.535 | 5.230 | 5.930 |  |
| medians and interquartile ranges | B | peak run-up speed (m/s), per bowler mean: median and interquartile range | 43 | 5.584 | 5.251 | 5.934 |  |
| medians and interquartile ranges | B | jump stride speed (m/s), per ball: median and interquartile range | 280 | 5.415 | 5.057 | 5.842 |  |
| medians and interquartile ranges | B | jump stride speed (m/s), per bowler mean: median and interquartile range | 43 | 5.457 | 5.109 | 5.857 |  |
| medians and interquartile ranges | B | back-foot contact speed (m/s), per ball: median and interquartile range | 280 | 5.200 | 4.720 | 5.570 |  |
| medians and interquartile ranges | B | back-foot contact speed (m/s), per bowler mean: median and interquartile range | 43 | 5.262 | 4.872 | 5.560 |  |
| medians and interquartile ranges | B | front-foot contact speed (m/s), per ball: median and interquartile range | 280 | 4.680 | 4.248 | 5.070 |  |
| medians and interquartile ranges | B | front-foot contact speed (m/s), per bowler mean: median and interquartile range | 43 | 4.754 | 4.307 | 5.075 |  |
| medians and interquartile ranges | B | change peak run-up to jump stride (m/s, later minus earlier; a drop is a negative change), per ball | 280 | -0.130 | -0.302 | 0.050 |  |
| medians and interquartile ranges | B | change peak run-up to jump stride (m/s, later minus earlier), per bowler mean | 43 | -0.160 | -0.266 | 0.008 |  |
| medians and interquartile ranges | B | change jump stride to back-foot contact (m/s, later minus earlier; a drop is a negative change), per ball | 280 | -0.250 | -0.380 | -0.070 |  |
| medians and interquartile ranges | B | change jump stride to back-foot contact (m/s, later minus earlier), per bowler mean | 43 | -0.199 | -0.340 | -0.118 |  |
| medians and interquartile ranges | B | change back-foot contact to front-foot contact (m/s, later minus earlier; a drop is a negative change), per ball | 280 | -0.480 | -0.633 | -0.350 |  |
| medians and interquartile ranges | B | change back-foot contact to front-foot contact (m/s, later minus earlier), per bowler mean | 43 | -0.489 | -0.595 | -0.387 |  |
| medians and interquartile ranges | C | peak run-up speed (m/s), per ball: median and interquartile range | 227 | 5.550 | 5.250 | 5.900 |  |
| medians and interquartile ranges | C | peak run-up speed (m/s), per bowler mean: median and interquartile range | 35 | 5.606 | 5.273 | 5.911 |  |
| medians and interquartile ranges | C | jump stride speed (m/s), per ball: median and interquartile range | 227 | 5.400 | 5.045 | 5.830 |  |
| medians and interquartile ranges | C | jump stride speed (m/s), per bowler mean: median and interquartile range | 35 | 5.457 | 5.116 | 5.857 |  |
| medians and interquartile ranges | C | back-foot contact speed (m/s), per ball: median and interquartile range | 227 | 5.170 | 4.705 | 5.560 |  |
| medians and interquartile ranges | C | back-foot contact speed (m/s), per bowler mean: median and interquartile range | 35 | 5.262 | 4.872 | 5.556 |  |
| medians and interquartile ranges | C | front-foot contact speed (m/s), per ball: median and interquartile range | 227 | 4.670 | 4.225 | 5.060 |  |
| medians and interquartile ranges | C | front-foot contact speed (m/s), per bowler mean: median and interquartile range | 35 | 4.669 | 4.297 | 5.025 |  |
| medians and interquartile ranges | C | change peak run-up to jump stride (m/s, later minus earlier; a drop is a negative change), per ball | 227 | -0.130 | -0.315 | 0.025 |  |
| medians and interquartile ranges | C | change peak run-up to jump stride (m/s, later minus earlier), per bowler mean | 35 | -0.166 | -0.311 | 0.007 |  |
| medians and interquartile ranges | C | change jump stride to back-foot contact (m/s, later minus earlier; a drop is a negative change), per ball | 227 | -0.240 | -0.380 | -0.080 |  |
| medians and interquartile ranges | C | change jump stride to back-foot contact (m/s, later minus earlier), per bowler mean | 35 | -0.196 | -0.367 | -0.118 |  |
| medians and interquartile ranges | C | change back-foot contact to front-foot contact (m/s, later minus earlier; a drop is a negative change), per ball | 227 | -0.470 | -0.625 | -0.360 |  |
| medians and interquartile ranges | C | change back-foot contact to front-foot contact (m/s, later minus earlier), per bowler mean | 35 | -0.466 | -0.578 | -0.412 |  |
| within bowler: later speed on peak run-up speed | D | slope of jump stride speed on peak run-up speed, within bowler (m/s per m/s) | 269 | 0.724 | 0.591 | 0.883 | below 0.001 |
| within bowler: later speed on peak run-up speed | D | slope of back-foot contact speed on peak run-up speed, within bowler (m/s per m/s) | 269 | 0.412 | 0.148 | 0.616 | 0.003 |
| within bowler: later speed on peak run-up speed | D | slope of front-foot contact speed on peak run-up speed, within bowler (m/s per m/s) | 269 | 0.299 | 0.040 | 0.515 | 0.023 |
| within bowler: later speed on peak run-up speed | A | slope of jump stride speed on peak run-up speed, within bowler (m/s per m/s) | 251 | 0.716 | 0.585 | 0.931 | below 0.001 |
| within bowler: later speed on peak run-up speed | A | slope of back-foot contact speed on peak run-up speed, within bowler (m/s per m/s) | 251 | 0.360 | 0.106 | 0.616 | 0.015 |
| within bowler: later speed on peak run-up speed | A | slope of front-foot contact speed on peak run-up speed, within bowler (m/s per m/s) | 251 | 0.231 | 0.011 | 0.509 | 0.072 |
| within bowler: later speed on peak run-up speed | B | slope of jump stride speed on peak run-up speed, within bowler (m/s per m/s) | 269 | 0.737 | 0.604 | 0.888 | below 0.001 |
| within bowler: later speed on peak run-up speed | B | slope of back-foot contact speed on peak run-up speed, within bowler (m/s per m/s) | 269 | 0.436 | 0.157 | 0.650 | 0.002 |
| within bowler: later speed on peak run-up speed | B | slope of front-foot contact speed on peak run-up speed, within bowler (m/s per m/s) | 269 | 0.298 | 0.035 | 0.509 | 0.023 |
| within bowler: later speed on peak run-up speed | C | slope of jump stride speed on peak run-up speed, within bowler (m/s per m/s) | 219 | 0.722 | 0.577 | 0.964 | below 0.001 |
| within bowler: later speed on peak run-up speed | C | slope of back-foot contact speed on peak run-up speed, within bowler (m/s per m/s) | 219 | 0.349 | 0.093 | 0.637 | 0.026 |
| within bowler: later speed on peak run-up speed | C | slope of front-foot contact speed on peak run-up speed, within bowler (m/s per m/s) | 219 | 0.211 | -0.031 | 0.495 | 0.121 |
| within bowler: later speed on peak run-up speed | D | comparison with rerun_extra X1d: slope of jump stride speed on peak run-up speed, within bowler, all 44 bowlers (no 4-ball minimum) | 280 | 0.720 | 0.591 | 0.863 |  |
| within bowler: later speed on peak run-up speed | D | comparison with rerun_extra X1d: slope of back-foot contact speed on peak run-up speed, within bowler, all 44 bowlers (no 4-ball minimum) | 280 | 0.398 | 0.142 | 0.601 |  |
| within bowler: later speed on peak run-up speed | D | comparison with rerun_extra X1d: slope of front-foot contact speed on peak run-up speed, within bowler, all 44 bowlers (no 4-ball minimum) | 280 | 0.260 | -0.028 | 0.490 |  |
| check on measurement noise | D | slope of back-foot contact speed on jump stride speed, within bowler (m/s per m/s) | 269 | 0.747 | 0.623 | 0.864 | below 0.001 |
| check on measurement noise | D | slope of front-foot contact speed on jump stride speed, within bowler (m/s per m/s) | 269 | 0.527 | 0.348 | 0.658 | below 0.001 |
| check on measurement noise | A | slope of back-foot contact speed on jump stride speed, within bowler (m/s per m/s) | 251 | 0.732 | 0.584 | 0.862 | below 0.001 |
| check on measurement noise | A | slope of front-foot contact speed on jump stride speed, within bowler (m/s per m/s) | 251 | 0.492 | 0.310 | 0.632 | below 0.001 |
| check on measurement noise | B | slope of back-foot contact speed on jump stride speed, within bowler (m/s per m/s) | 269 | 0.780 | 0.638 | 0.910 | below 0.001 |
| check on measurement noise | B | slope of front-foot contact speed on jump stride speed, within bowler (m/s per m/s) | 269 | 0.509 | 0.330 | 0.645 | below 0.001 |
| check on measurement noise | C | slope of back-foot contact speed on jump stride speed, within bowler (m/s per m/s) | 219 | 0.724 | 0.563 | 0.869 | below 0.001 |
| check on measurement noise | C | slope of front-foot contact speed on jump stride speed, within bowler (m/s per m/s) | 219 | 0.482 | 0.266 | 0.641 | below 0.001 |
| check on measurement noise | D | single-ball ICC(1) of peak run-up speed | 280 | 0.733 |  |  |  |
| check on measurement noise | D | single-ball ICC(1) of jump stride speed | 280 | 0.705 |  |  |  |
| check on measurement noise | D | single-ball ICC(1) of back-foot contact speed | 280 | 0.659 |  |  |  |
| check on measurement noise | D | single-ball ICC(1) of front-foot contact speed | 280 | 0.656 |  |  |  |
| check on measurement noise | A | single-ball ICC(1) of peak run-up speed | 280 | 0.753 |  |  |  |
| check on measurement noise | A | single-ball ICC(1) of jump stride speed | 280 | 0.714 |  |  |  |
| check on measurement noise | A | single-ball ICC(1) of back-foot contact speed | 280 | 0.654 |  |  |  |
| check on measurement noise | A | single-ball ICC(1) of front-foot contact speed | 280 | 0.650 |  |  |  |
| check on measurement noise | B | single-ball ICC(1) of peak run-up speed | 280 | 0.733 |  |  |  |
| check on measurement noise | B | single-ball ICC(1) of jump stride speed | 280 | 0.695 |  |  |  |
| check on measurement noise | B | single-ball ICC(1) of back-foot contact speed | 280 | 0.634 |  |  |  |
| check on measurement noise | B | single-ball ICC(1) of front-foot contact speed | 280 | 0.658 |  |  |  |
| check on measurement noise | C | single-ball ICC(1) of peak run-up speed | 227 | 0.751 |  |  |  |
| check on measurement noise | C | single-ball ICC(1) of jump stride speed | 227 | 0.713 |  |  |  |
| check on measurement noise | C | single-ball ICC(1) of back-foot contact speed | 227 | 0.670 |  |  |  |
| check on measurement noise | C | single-ball ICC(1) of front-foot contact speed | 227 | 0.667 |  |  |  |
| check on measurement noise | D | slope expected from noise alone in the peak run-up field |  |  |  |  |  |
| check on measurement noise | D | implied noise share of the within-bowler variance in peak run-up if the true carry to the jump stride were 1 to 1 (1 minus the section b slope) | 269 | 0.276 | 0.117 | 0.409 |  |
| check on measurement noise | D | implied noise SD in peak run-up (m/s) for that share | 269 | 0.135 | 0.088 | 0.164 |  |
| check on measurement noise | A | slope expected from noise alone in the peak run-up field |  |  |  |  |  |
| check on measurement noise | A | implied noise share of the within-bowler variance in peak run-up if the true carry to the jump stride were 1 to 1 (1 minus the section b slope) | 251 | 0.284 | 0.069 | 0.415 |  |
| check on measurement noise | A | implied noise SD in peak run-up (m/s) for that share | 251 | 0.123 | 0.061 | 0.149 |  |
| check on measurement noise | B | slope expected from noise alone in the peak run-up field |  |  |  |  |  |
| check on measurement noise | B | implied noise share of the within-bowler variance in peak run-up if the true carry to the jump stride were 1 to 1 (1 minus the section b slope) | 269 | 0.263 | 0.112 | 0.396 |  |
| check on measurement noise | B | implied noise SD in peak run-up (m/s) for that share | 269 | 0.132 | 0.086 | 0.162 |  |
| check on measurement noise | C | slope expected from noise alone in the peak run-up field |  |  |  |  |  |
| check on measurement noise | C | implied noise share of the within-bowler variance in peak run-up if the true carry to the jump stride were 1 to 1 (1 minus the section b slope) | 219 | 0.278 | 0.036 | 0.423 |  |
| check on measurement noise | C | implied noise SD in peak run-up (m/s) for that share | 219 | 0.126 | 0.046 | 0.156 |  |
| between bowlers: later speed on peak run-up speed | D | slope of jump stride speed on peak run-up speed, bowler means, workshop means not removed (m/s per m/s) | 44 | 0.924 | 0.802 | 1.047 | below 0.001 |
| between bowlers: later speed on peak run-up speed | D | slope of jump stride speed on peak run-up speed, bowler means, workshop means removed (m/s per m/s) | 44 | 0.920 | 0.810 | 1.031 | below 0.001 |
| between bowlers: later speed on peak run-up speed | D | slope of back-foot contact speed on peak run-up speed, bowler means, workshop means not removed (m/s per m/s) | 44 | 0.799 | 0.620 | 0.978 | below 0.001 |
| between bowlers: later speed on peak run-up speed | D | slope of back-foot contact speed on peak run-up speed, bowler means, workshop means removed (m/s per m/s) | 44 | 0.795 | 0.612 | 0.978 | below 0.001 |
| between bowlers: later speed on peak run-up speed | D | slope of front-foot contact speed on peak run-up speed, bowler means, workshop means not removed (m/s per m/s) | 44 | 0.595 | 0.360 | 0.830 | below 0.001 |
| between bowlers: later speed on peak run-up speed | D | slope of front-foot contact speed on peak run-up speed, bowler means, workshop means removed (m/s per m/s) | 44 | 0.596 | 0.355 | 0.838 | below 0.001 |
| between bowlers: later speed on peak run-up speed | A | slope of jump stride speed on peak run-up speed, bowler means, workshop means not removed (m/s per m/s) | 52 | 0.904 | 0.791 | 1.017 | below 0.001 |
| between bowlers: later speed on peak run-up speed | A | slope of jump stride speed on peak run-up speed, bowler means, workshop means removed (m/s per m/s) | 52 | 0.897 | 0.792 | 1.003 | below 0.001 |
| between bowlers: later speed on peak run-up speed | A | slope of back-foot contact speed on peak run-up speed, bowler means, workshop means not removed (m/s per m/s) | 52 | 0.751 | 0.590 | 0.912 | below 0.001 |
| between bowlers: later speed on peak run-up speed | A | slope of back-foot contact speed on peak run-up speed, bowler means, workshop means removed (m/s per m/s) | 52 | 0.740 | 0.576 | 0.904 | below 0.001 |
| between bowlers: later speed on peak run-up speed | A | slope of front-foot contact speed on peak run-up speed, bowler means, workshop means not removed (m/s per m/s) | 52 | 0.560 | 0.353 | 0.767 | below 0.001 |
| between bowlers: later speed on peak run-up speed | A | slope of front-foot contact speed on peak run-up speed, bowler means, workshop means removed (m/s per m/s) | 52 | 0.553 | 0.341 | 0.764 | below 0.001 |
| between bowlers: later speed on peak run-up speed | B | slope of jump stride speed on peak run-up speed, bowler means, workshop means not removed (m/s per m/s) | 43 | 0.921 | 0.798 | 1.045 | below 0.001 |
| between bowlers: later speed on peak run-up speed | B | slope of jump stride speed on peak run-up speed, bowler means, workshop means removed (m/s per m/s) | 43 | 0.916 | 0.806 | 1.027 | below 0.001 |
| between bowlers: later speed on peak run-up speed | B | slope of back-foot contact speed on peak run-up speed, bowler means, workshop means not removed (m/s per m/s) | 43 | 0.797 | 0.620 | 0.973 | below 0.001 |
| between bowlers: later speed on peak run-up speed | B | slope of back-foot contact speed on peak run-up speed, bowler means, workshop means removed (m/s per m/s) | 43 | 0.791 | 0.610 | 0.971 | below 0.001 |
| between bowlers: later speed on peak run-up speed | B | slope of front-foot contact speed on peak run-up speed, bowler means, workshop means not removed (m/s per m/s) | 43 | 0.589 | 0.350 | 0.829 | below 0.001 |
| between bowlers: later speed on peak run-up speed | B | slope of front-foot contact speed on peak run-up speed, bowler means, workshop means removed (m/s per m/s) | 43 | 0.589 | 0.342 | 0.835 | below 0.001 |
| between bowlers: later speed on peak run-up speed | C | slope of jump stride speed on peak run-up speed, bowler means, workshop means not removed (m/s per m/s) | 35 | 0.947 | 0.794 | 1.101 | below 0.001 |
| between bowlers: later speed on peak run-up speed | C | slope of jump stride speed on peak run-up speed, bowler means, workshop means removed (m/s per m/s) | 35 | 0.942 | 0.804 | 1.081 | below 0.001 |
| between bowlers: later speed on peak run-up speed | C | slope of back-foot contact speed on peak run-up speed, bowler means, workshop means not removed (m/s per m/s) | 35 | 0.839 | 0.621 | 1.057 | below 0.001 |
| between bowlers: later speed on peak run-up speed | C | slope of back-foot contact speed on peak run-up speed, bowler means, workshop means removed (m/s per m/s) | 35 | 0.834 | 0.606 | 1.062 | below 0.001 |
| between bowlers: later speed on peak run-up speed | C | slope of front-foot contact speed on peak run-up speed, bowler means, workshop means not removed (m/s per m/s) | 35 | 0.627 | 0.339 | 0.915 | below 0.001 |
| between bowlers: later speed on peak run-up speed | C | slope of front-foot contact speed on peak run-up speed, bowler means, workshop means removed (m/s per m/s) | 35 | 0.628 | 0.326 | 0.930 | below 0.001 |
| within bowler: ball speed on each approach speed | D | slope of ball speed (km/h) on peak run-up speed (m/s), within bowler (km/h per m/s) | 269 | 1.186 | -0.921 | 3.057 | 0.247 |
| within bowler: ball speed on each approach speed | D | slope of ball speed (km/h) on jump stride speed (m/s), within bowler (km/h per m/s) | 269 | 1.198 | -1.304 | 3.742 | 0.370 |
| within bowler: ball speed on each approach speed | D | slope of ball speed (km/h) on back-foot contact speed (m/s), within bowler (km/h per m/s) | 269 | 1.313 | -0.552 | 3.372 | 0.193 |
| within bowler: ball speed on each approach speed | D | slope of ball speed (km/h) on front-foot contact speed (m/s), within bowler (km/h per m/s) | 269 | 0.722 | -1.677 | 3.245 | 0.549 |
| within bowler: ball speed on each approach speed | A | slope of ball speed (km/h) on peak run-up speed (m/s), within bowler (km/h per m/s) | 251 | 0.524 | -1.339 | 2.922 | 0.603 |
| within bowler: ball speed on each approach speed | A | slope of ball speed (km/h) on jump stride speed (m/s), within bowler (km/h per m/s) | 251 | 0.743 | -1.830 | 3.698 | 0.599 |
| within bowler: ball speed on each approach speed | A | slope of ball speed (km/h) on back-foot contact speed (m/s), within bowler (km/h per m/s) | 251 | 0.754 | -1.029 | 2.812 | 0.449 |
| within bowler: ball speed on each approach speed | A | slope of ball speed (km/h) on front-foot contact speed (m/s), within bowler (km/h per m/s) | 251 | -0.121 | -2.447 | 2.477 | 0.923 |
| within bowler: ball speed on each approach speed | B | slope of ball speed (km/h) on peak run-up speed (m/s), within bowler (km/h per m/s) | 269 | 0.534 | -2.282 | 2.721 | 0.668 |
| within bowler: ball speed on each approach speed | B | slope of ball speed (km/h) on jump stride speed (m/s), within bowler (km/h per m/s) | 269 | -0.359 | -4.554 | 3.088 | 0.856 |
| within bowler: ball speed on each approach speed | B | slope of ball speed (km/h) on back-foot contact speed (m/s), within bowler (km/h per m/s) | 269 | -0.768 | -5.175 | 2.848 | 0.720 |
| within bowler: ball speed on each approach speed | B | slope of ball speed (km/h) on front-foot contact speed (m/s), within bowler (km/h per m/s) | 269 | 0.625 | -1.646 | 2.971 | 0.606 |
| within bowler: ball speed on each approach speed | C | slope of ball speed (km/h) on peak run-up speed (m/s), within bowler (km/h per m/s) | 219 | 0.374 | -1.698 | 2.715 | 0.726 |
| within bowler: ball speed on each approach speed | C | slope of ball speed (km/h) on jump stride speed (m/s), within bowler (km/h per m/s) | 219 | 0.399 | -2.212 | 3.399 | 0.780 |
| within bowler: ball speed on each approach speed | C | slope of ball speed (km/h) on back-foot contact speed (m/s), within bowler (km/h per m/s) | 219 | 0.630 | -1.256 | 2.759 | 0.548 |
| within bowler: ball speed on each approach speed | C | slope of ball speed (km/h) on front-foot contact speed (m/s), within bowler (km/h per m/s) | 219 | 0.035 | -2.498 | 2.835 | 0.979 |
| within bowler: ball speed on each approach speed | D | comparison: slope of ball speed on jump stride speed, within bowler, all 44 bowlers (no 4-ball minimum) | 280 | 1.291 | -1.246 | 3.912 |  |
| within bowler: ball speed on each approach speed | D | comparison: the same with ball order (linear and squared) also held, all 44 bowlers; coefficient of jump stride speed | 280 | 1.159 | -1.551 | 3.860 |  |
| within bowler: ball speed on each approach speed | D | copy from block 0: primary model M1 within-bowler term for jump stride speed (km/h per m/s) | 280 | 1.277 | -0.733 | 3.287 | 0.213 |
| published comparison values | published | published, different measure: elite men, centre of mass speed at back-foot contact (m/s) | 20 | 5.760 |  |  |  |
| published comparison values | published | published, different measure: elite men, centre of mass speed at front-foot contact (m/s) | 20 | 5.230 |  |  |  |
| published comparison values | published | published, different measure: elite women, centre of mass speed at back-foot contact (m/s) | 20 | 5.310 |  |  |  |
| published comparison values | published | published, different measure: elite women, centre of mass speed at front-foot contact (m/s) | 20 | 4.930 |  |  |  |
| published comparison values | published | published, different measure: elite men, change in centre of mass speed from back-foot contact to front-foot contact (m/s, later minus earlier) | 20 | -0.530 |  |  |  |
| published comparison values | published | published, different measure: elite women, change in centre of mass speed from back-foot contact to front-foot contact (m/s, later minus earlier) | 20 | -0.380 |  |  |  |

Source: 28_Approach_speed_through_delivery.csv, all rows. Estimates and bounds are rounded to three decimals and p values to three decimals. The notes column of the file gives the method for each row and is not repeated here. Table D1 in the paper is the primary-count (scheme D) subset of parts a, b, c and f.

## Table S11. Checks raised by outside review: ceilings in the peak rotation speeds (part a), order by workshop and closeness to the ceiling (b), consistent bowlers by workshop pair (c), measures that allow for the number of balls (e), matched against unmatched suit rows (g), elbow flexion at its limit (h), expected shares with correlated timings (i) and approach-speed slope in plain units (j), primary bowler count

| Part | Group | Measure | n | Estimate | Lower | Upper | p |
|---|---|---|---|---|---|---|---|
| a | analysis balls: hip peak, BLR001 (Bengaluru) | minimum | 142 | 325.000 |  |  |  |
| a | analysis balls: hip peak, BLR001 (Bengaluru) | median | 142 | 772.500 |  |  |  |
| a | analysis balls: hip peak, BLR001 (Bengaluru) | 95th percentile | 142 | 1228.750 |  |  |  |
| a | analysis balls: hip peak, BLR001 (Bengaluru) | 99th percentile | 142 | 1509.260 |  |  |  |
| a | analysis balls: hip peak, BLR001 (Bengaluru) | maximum | 142 | 1683.000 |  |  |  |
| a | analysis balls: hip peak, BLR001 (Bengaluru) | median as a share of the maximum | 142 | 0.459 |  |  |  |
| a | analysis balls: hip peak, BLR001 (Bengaluru) | share of balls within 2% of the workshop maximum (at or above 0.98 x maximum) | 142 | 0.007 |  |  |  |
| a | analysis balls: hip peak, BLR001 (Bengaluru) | number of balls exactly at the maximum | 142 | 1.000 |  |  |  |
| a | analysis balls: hip peak, BLR001 (Bengaluru) | number of balls in the top 5% (at or above the 95th percentile) | 142 | 8.000 |  |  |  |
| a | analysis balls: hip peak, BLR001 (Bengaluru) | number of distinct values among the top 5% of balls | 142 | 8.000 |  |  |  |
| a | analysis balls: hip peak, BLR001 (Bengaluru) | visible ceiling by the stated rule: at least 10% of the balls lie within 2% of the workshop maximum, or at least 3 balls sit exactly at the maximum value (1 = yes, 0 = no) | 142 | 0.000 |  |  |  |
| a | analysis balls: hip peak, DEL002 (Delhi) | minimum | 30 | 332.000 |  |  |  |
| a | analysis balls: hip peak, DEL002 (Delhi) | median | 30 | 639.000 |  |  |  |
| a | analysis balls: hip peak, DEL002 (Delhi) | 95th percentile | 30 | 1352.000 |  |  |  |
| a | analysis balls: hip peak, DEL002 (Delhi) | 99th percentile | 30 | 1447.640 |  |  |  |
| a | analysis balls: hip peak, DEL002 (Delhi) | maximum | 30 | 1472.000 |  |  |  |
| a | analysis balls: hip peak, DEL002 (Delhi) | median as a share of the maximum | 30 | 0.434 |  |  |  |
| a | analysis balls: hip peak, DEL002 (Delhi) | share of balls within 2% of the workshop maximum (at or above 0.98 x maximum) | 30 | 0.033 |  |  |  |
| a | analysis balls: hip peak, DEL002 (Delhi) | number of balls exactly at the maximum | 30 | 1.000 |  |  |  |
| a | analysis balls: hip peak, DEL002 (Delhi) | number of balls in the top 5% (at or above the 95th percentile) | 30 | 2.000 |  |  |  |
| a | analysis balls: hip peak, DEL002 (Delhi) | number of distinct values among the top 5% of balls | 30 | 2.000 |  |  |  |
| a | analysis balls: hip peak, DEL002 (Delhi) | visible ceiling by the stated rule: at least 10% of the balls lie within 2% of the workshop maximum, or at least 3 balls sit exactly at the maximum value (1 = yes, 0 = no) | 30 | 0.000 |  |  |  |
| a | analysis balls: hip peak, LDH001 (Ludhiana) | minimum | 60 | 475.000 |  |  |  |
| a | analysis balls: hip peak, LDH001 (Ludhiana) | median | 60 | 829.000 |  |  |  |
| a | analysis balls: hip peak, LDH001 (Ludhiana) | 95th percentile | 60 | 1072.550 |  |  |  |
| a | analysis balls: hip peak, LDH001 (Ludhiana) | 99th percentile | 60 | 1153.040 |  |  |  |
| a | analysis balls: hip peak, LDH001 (Ludhiana) | maximum | 60 | 1238.000 |  |  |  |
| a | analysis balls: hip peak, LDH001 (Ludhiana) | median as a share of the maximum | 60 | 0.670 |  |  |  |
| a | analysis balls: hip peak, LDH001 (Ludhiana) | share of balls within 2% of the workshop maximum (at or above 0.98 x maximum) | 60 | 0.017 |  |  |  |
| a | analysis balls: hip peak, LDH001 (Ludhiana) | number of balls exactly at the maximum | 60 | 1.000 |  |  |  |
| a | analysis balls: hip peak, LDH001 (Ludhiana) | number of balls in the top 5% (at or above the 95th percentile) | 60 | 3.000 |  |  |  |
| a | analysis balls: hip peak, LDH001 (Ludhiana) | number of distinct values among the top 5% of balls | 60 | 3.000 |  |  |  |
| a | analysis balls: hip peak, LDH001 (Ludhiana) | visible ceiling by the stated rule: at least 10% of the balls lie within 2% of the workshop maximum, or at least 3 balls sit exactly at the maximum value (1 = yes, 0 = no) | 60 | 0.000 |  |  |  |
| a | analysis balls: hip peak, RAI001 (Raipur) | minimum | 48 | 402.000 |  |  |  |
| a | analysis balls: hip peak, RAI001 (Raipur) | median | 48 | 673.500 |  |  |  |
| a | analysis balls: hip peak, RAI001 (Raipur) | 95th percentile | 48 | 1013.050 |  |  |  |
| a | analysis balls: hip peak, RAI001 (Raipur) | 99th percentile | 48 | 1071.520 |  |  |  |
| a | analysis balls: hip peak, RAI001 (Raipur) | maximum | 48 | 1111.000 |  |  |  |
| a | analysis balls: hip peak, RAI001 (Raipur) | median as a share of the maximum | 48 | 0.606 |  |  |  |
| a | analysis balls: hip peak, RAI001 (Raipur) | share of balls within 2% of the workshop maximum (at or above 0.98 x maximum) | 48 | 0.021 |  |  |  |
| a | analysis balls: hip peak, RAI001 (Raipur) | number of balls exactly at the maximum | 48 | 1.000 |  |  |  |
| a | analysis balls: hip peak, RAI001 (Raipur) | number of balls in the top 5% (at or above the 95th percentile) | 48 | 3.000 |  |  |  |
| a | analysis balls: hip peak, RAI001 (Raipur) | number of distinct values among the top 5% of balls | 48 | 3.000 |  |  |  |
| a | analysis balls: hip peak, RAI001 (Raipur) | visible ceiling by the stated rule: at least 10% of the balls lie within 2% of the workshop maximum, or at least 3 balls sit exactly at the maximum value (1 = yes, 0 = no) | 48 | 0.000 |  |  |  |
| a | analysis balls: back peak, BLR001 (Bengaluru) | minimum | 142 | 254.000 |  |  |  |
| a | analysis balls: back peak, BLR001 (Bengaluru) | median | 142 | 699.000 |  |  |  |
| a | analysis balls: back peak, BLR001 (Bengaluru) | 95th percentile | 142 | 1204.200 |  |  |  |
| a | analysis balls: back peak, BLR001 (Bengaluru) | 99th percentile | 142 | 1439.540 |  |  |  |
| a | analysis balls: back peak, BLR001 (Bengaluru) | maximum | 142 | 1503.000 |  |  |  |
| a | analysis balls: back peak, BLR001 (Bengaluru) | median as a share of the maximum | 142 | 0.465 |  |  |  |
| a | analysis balls: back peak, BLR001 (Bengaluru) | share of balls within 2% of the workshop maximum (at or above 0.98 x maximum) | 142 | 0.014 |  |  |  |
| a | analysis balls: back peak, BLR001 (Bengaluru) | number of balls exactly at the maximum | 142 | 1.000 |  |  |  |
| a | analysis balls: back peak, BLR001 (Bengaluru) | number of balls in the top 5% (at or above the 95th percentile) | 142 | 8.000 |  |  |  |
| a | analysis balls: back peak, BLR001 (Bengaluru) | number of distinct values among the top 5% of balls | 142 | 8.000 |  |  |  |
| a | analysis balls: back peak, BLR001 (Bengaluru) | visible ceiling by the stated rule: at least 10% of the balls lie within 2% of the workshop maximum, or at least 3 balls sit exactly at the maximum value (1 = yes, 0 = no) | 142 | 0.000 |  |  |  |
| a | analysis balls: back peak, DEL002 (Delhi) | minimum | 30 | 444.000 |  |  |  |
| a | analysis balls: back peak, DEL002 (Delhi) | median | 30 | 789.000 |  |  |  |
| a | analysis balls: back peak, DEL002 (Delhi) | 95th percentile | 30 | 1505.550 |  |  |  |
| a | analysis balls: back peak, DEL002 (Delhi) | 99th percentile | 30 | 1552.400 |  |  |  |
| a | analysis balls: back peak, DEL002 (Delhi) | maximum | 30 | 1564.000 |  |  |  |
| a | analysis balls: back peak, DEL002 (Delhi) | median as a share of the maximum | 30 | 0.504 |  |  |  |
| a | analysis balls: back peak, DEL002 (Delhi) | share of balls within 2% of the workshop maximum (at or above 0.98 x maximum) | 30 | 0.033 |  |  |  |
| a | analysis balls: back peak, DEL002 (Delhi) | number of balls exactly at the maximum | 30 | 1.000 |  |  |  |
| a | analysis balls: back peak, DEL002 (Delhi) | number of balls in the top 5% (at or above the 95th percentile) | 30 | 2.000 |  |  |  |
| a | analysis balls: back peak, DEL002 (Delhi) | number of distinct values among the top 5% of balls | 30 | 2.000 |  |  |  |
| a | analysis balls: back peak, DEL002 (Delhi) | visible ceiling by the stated rule: at least 10% of the balls lie within 2% of the workshop maximum, or at least 3 balls sit exactly at the maximum value (1 = yes, 0 = no) | 30 | 0.000 |  |  |  |
| a | analysis balls: back peak, LDH001 (Ludhiana) | minimum | 60 | 523.000 |  |  |  |
| a | analysis balls: back peak, LDH001 (Ludhiana) | median | 60 | 870.000 |  |  |  |
| a | analysis balls: back peak, LDH001 (Ludhiana) | 95th percentile | 60 | 1122.700 |  |  |  |
| a | analysis balls: back peak, LDH001 (Ludhiana) | 99th percentile | 60 | 1357.440 |  |  |  |
| a | analysis balls: back peak, LDH001 (Ludhiana) | maximum | 60 | 1407.000 |  |  |  |
| a | analysis balls: back peak, LDH001 (Ludhiana) | median as a share of the maximum | 60 | 0.618 |  |  |  |
| a | analysis balls: back peak, LDH001 (Ludhiana) | share of balls within 2% of the workshop maximum (at or above 0.98 x maximum) | 60 | 0.017 |  |  |  |
| a | analysis balls: back peak, LDH001 (Ludhiana) | number of balls exactly at the maximum | 60 | 1.000 |  |  |  |
| a | analysis balls: back peak, LDH001 (Ludhiana) | number of balls in the top 5% (at or above the 95th percentile) | 60 | 3.000 |  |  |  |
| a | analysis balls: back peak, LDH001 (Ludhiana) | number of distinct values among the top 5% of balls | 60 | 3.000 |  |  |  |
| a | analysis balls: back peak, LDH001 (Ludhiana) | visible ceiling by the stated rule: at least 10% of the balls lie within 2% of the workshop maximum, or at least 3 balls sit exactly at the maximum value (1 = yes, 0 = no) | 60 | 0.000 |  |  |  |
| a | analysis balls: back peak, RAI001 (Raipur) | minimum | 48 | 353.000 |  |  |  |
| a | analysis balls: back peak, RAI001 (Raipur) | median | 48 | 949.500 |  |  |  |
| a | analysis balls: back peak, RAI001 (Raipur) | 95th percentile | 48 | 1623.350 |  |  |  |
| a | analysis balls: back peak, RAI001 (Raipur) | 99th percentile | 48 | 1757.770 |  |  |  |
| a | analysis balls: back peak, RAI001 (Raipur) | maximum | 48 | 1762.000 |  |  |  |
| a | analysis balls: back peak, RAI001 (Raipur) | median as a share of the maximum | 48 | 0.539 |  |  |  |
| a | analysis balls: back peak, RAI001 (Raipur) | share of balls within 2% of the workshop maximum (at or above 0.98 x maximum) | 48 | 0.042 |  |  |  |
| a | analysis balls: back peak, RAI001 (Raipur) | number of balls exactly at the maximum | 48 | 1.000 |  |  |  |
| a | analysis balls: back peak, RAI001 (Raipur) | number of balls in the top 5% (at or above the 95th percentile) | 48 | 3.000 |  |  |  |
| a | analysis balls: back peak, RAI001 (Raipur) | number of distinct values among the top 5% of balls | 48 | 3.000 |  |  |  |
| a | analysis balls: back peak, RAI001 (Raipur) | visible ceiling by the stated rule: at least 10% of the balls lie within 2% of the workshop maximum, or at least 3 balls sit exactly at the maximum value (1 = yes, 0 = no) | 48 | 0.000 |  |  |  |
| a | analysis balls: shoulder peak, BLR001 (Bengaluru) | minimum | 142 | 368.000 |  |  |  |
| a | analysis balls: shoulder peak, BLR001 (Bengaluru) | median | 142 | 1161.000 |  |  |  |
| a | analysis balls: shoulder peak, BLR001 (Bengaluru) | 95th percentile | 142 | 1816.100 |  |  |  |
| a | analysis balls: shoulder peak, BLR001 (Bengaluru) | 99th percentile | 142 | 1991.450 |  |  |  |
| a | analysis balls: shoulder peak, BLR001 (Bengaluru) | maximum | 142 | 2121.000 |  |  |  |
| a | analysis balls: shoulder peak, BLR001 (Bengaluru) | median as a share of the maximum | 142 | 0.547 |  |  |  |
| a | analysis balls: shoulder peak, BLR001 (Bengaluru) | share of balls within 2% of the workshop maximum (at or above 0.98 x maximum) | 142 | 0.007 |  |  |  |
| a | analysis balls: shoulder peak, BLR001 (Bengaluru) | number of balls exactly at the maximum | 142 | 1.000 |  |  |  |
| a | analysis balls: shoulder peak, BLR001 (Bengaluru) | number of balls in the top 5% (at or above the 95th percentile) | 142 | 8.000 |  |  |  |
| a | analysis balls: shoulder peak, BLR001 (Bengaluru) | number of distinct values among the top 5% of balls | 142 | 8.000 |  |  |  |
| a | analysis balls: shoulder peak, BLR001 (Bengaluru) | visible ceiling by the stated rule: at least 10% of the balls lie within 2% of the workshop maximum, or at least 3 balls sit exactly at the maximum value (1 = yes, 0 = no) | 142 | 0.000 |  |  |  |
| a | analysis balls: shoulder peak, DEL002 (Delhi) | minimum | 30 | 334.000 |  |  |  |
| a | analysis balls: shoulder peak, DEL002 (Delhi) | median | 30 | 687.000 |  |  |  |
| a | analysis balls: shoulder peak, DEL002 (Delhi) | 95th percentile | 30 | 1021.550 |  |  |  |
| a | analysis balls: shoulder peak, DEL002 (Delhi) | 99th percentile | 30 | 1291.570 |  |  |  |
| a | analysis balls: shoulder peak, DEL002 (Delhi) | maximum | 30 | 1398.000 |  |  |  |
| a | analysis balls: shoulder peak, DEL002 (Delhi) | median as a share of the maximum | 30 | 0.491 |  |  |  |
| a | analysis balls: shoulder peak, DEL002 (Delhi) | share of balls within 2% of the workshop maximum (at or above 0.98 x maximum) | 30 | 0.033 |  |  |  |
| a | analysis balls: shoulder peak, DEL002 (Delhi) | number of balls exactly at the maximum | 30 | 1.000 |  |  |  |
| a | analysis balls: shoulder peak, DEL002 (Delhi) | number of balls in the top 5% (at or above the 95th percentile) | 30 | 2.000 |  |  |  |
| a | analysis balls: shoulder peak, DEL002 (Delhi) | number of distinct values among the top 5% of balls | 30 | 2.000 |  |  |  |
| a | analysis balls: shoulder peak, DEL002 (Delhi) | visible ceiling by the stated rule: at least 10% of the balls lie within 2% of the workshop maximum, or at least 3 balls sit exactly at the maximum value (1 = yes, 0 = no) | 30 | 0.000 |  |  |  |
| a | analysis balls: shoulder peak, LDH001 (Ludhiana) | minimum | 60 | 856.000 |  |  |  |
| a | analysis balls: shoulder peak, LDH001 (Ludhiana) | median | 60 | 1129.500 |  |  |  |
| a | analysis balls: shoulder peak, LDH001 (Ludhiana) | 95th percentile | 60 | 1772.650 |  |  |  |
| a | analysis balls: shoulder peak, LDH001 (Ludhiana) | 99th percentile | 60 | 1913.530 |  |  |  |
| a | analysis balls: shoulder peak, LDH001 (Ludhiana) | maximum | 60 | 1992.000 |  |  |  |
| a | analysis balls: shoulder peak, LDH001 (Ludhiana) | median as a share of the maximum | 60 | 0.567 |  |  |  |
| a | analysis balls: shoulder peak, LDH001 (Ludhiana) | share of balls within 2% of the workshop maximum (at or above 0.98 x maximum) | 60 | 0.017 |  |  |  |
| a | analysis balls: shoulder peak, LDH001 (Ludhiana) | number of balls exactly at the maximum | 60 | 1.000 |  |  |  |
| a | analysis balls: shoulder peak, LDH001 (Ludhiana) | number of balls in the top 5% (at or above the 95th percentile) | 60 | 3.000 |  |  |  |
| a | analysis balls: shoulder peak, LDH001 (Ludhiana) | number of distinct values among the top 5% of balls | 60 | 3.000 |  |  |  |
| a | analysis balls: shoulder peak, LDH001 (Ludhiana) | visible ceiling by the stated rule: at least 10% of the balls lie within 2% of the workshop maximum, or at least 3 balls sit exactly at the maximum value (1 = yes, 0 = no) | 60 | 0.000 |  |  |  |
| a | analysis balls: shoulder peak, RAI001 (Raipur) | minimum | 48 | 318.000 |  |  |  |
| a | analysis balls: shoulder peak, RAI001 (Raipur) | median | 48 | 952.500 |  |  |  |
| a | analysis balls: shoulder peak, RAI001 (Raipur) | 95th percentile | 48 | 1625.400 |  |  |  |
| a | analysis balls: shoulder peak, RAI001 (Raipur) | 99th percentile | 48 | 1681.510 |  |  |  |
| a | analysis balls: shoulder peak, RAI001 (Raipur) | maximum | 48 | 1713.000 |  |  |  |
| a | analysis balls: shoulder peak, RAI001 (Raipur) | median as a share of the maximum | 48 | 0.556 |  |  |  |
| a | analysis balls: shoulder peak, RAI001 (Raipur) | share of balls within 2% of the workshop maximum (at or above 0.98 x maximum) | 48 | 0.021 |  |  |  |
| a | analysis balls: shoulder peak, RAI001 (Raipur) | number of balls exactly at the maximum | 48 | 1.000 |  |  |  |
| a | analysis balls: shoulder peak, RAI001 (Raipur) | number of balls in the top 5% (at or above the 95th percentile) | 48 | 3.000 |  |  |  |
| a | analysis balls: shoulder peak, RAI001 (Raipur) | number of distinct values among the top 5% of balls | 48 | 3.000 |  |  |  |
| a | analysis balls: shoulder peak, RAI001 (Raipur) | visible ceiling by the stated rule: at least 10% of the balls lie within 2% of the workshop maximum, or at least 3 balls sit exactly at the maximum value (1 = yes, 0 = no) | 48 | 0.000 |  |  |  |
| a | analysis balls: arm peak, BLR001 (Bengaluru) | minimum | 142 | 1108.000 |  |  |  |
| a | analysis balls: arm peak, BLR001 (Bengaluru) | median | 142 | 2679.000 |  |  |  |
| a | analysis balls: arm peak, BLR001 (Bengaluru) | 95th percentile | 142 | 3078.850 |  |  |  |
| a | analysis balls: arm peak, BLR001 (Bengaluru) | 99th percentile | 142 | 3137.360 |  |  |  |
| a | analysis balls: arm peak, BLR001 (Bengaluru) | maximum | 142 | 3155.000 |  |  |  |
| a | analysis balls: arm peak, BLR001 (Bengaluru) | median as a share of the maximum | 142 | 0.849 |  |  |  |
| a | analysis balls: arm peak, BLR001 (Bengaluru) | share of balls within 2% of the workshop maximum (at or above 0.98 x maximum) | 142 | 0.035 |  |  |  |
| a | analysis balls: arm peak, BLR001 (Bengaluru) | number of balls exactly at the maximum | 142 | 1.000 |  |  |  |
| a | analysis balls: arm peak, BLR001 (Bengaluru) | number of balls in the top 5% (at or above the 95th percentile) | 142 | 8.000 |  |  |  |
| a | analysis balls: arm peak, BLR001 (Bengaluru) | number of distinct values among the top 5% of balls | 142 | 6.000 |  |  |  |
| a | analysis balls: arm peak, BLR001 (Bengaluru) | visible ceiling by the stated rule: at least 10% of the balls lie within 2% of the workshop maximum, or at least 3 balls sit exactly at the maximum value (1 = yes, 0 = no) | 142 | 0.000 |  |  |  |
| a | analysis balls: arm peak, DEL002 (Delhi) | minimum | 30 | 1119.000 |  |  |  |
| a | analysis balls: arm peak, DEL002 (Delhi) | median | 30 | 1653.500 |  |  |  |
| a | analysis balls: arm peak, DEL002 (Delhi) | 95th percentile | 30 | 1762.000 |  |  |  |
| a | analysis balls: arm peak, DEL002 (Delhi) | 99th percentile | 30 | 1804.600 |  |  |  |
| a | analysis balls: arm peak, DEL002 (Delhi) | maximum | 30 | 1822.000 |  |  |  |
| a | analysis balls: arm peak, DEL002 (Delhi) | median as a share of the maximum | 30 | 0.908 |  |  |  |
| a | analysis balls: arm peak, DEL002 (Delhi) | share of balls within 2% of the workshop maximum (at or above 0.98 x maximum) | 30 | 0.033 |  |  |  |
| a | analysis balls: arm peak, DEL002 (Delhi) | number of balls exactly at the maximum | 30 | 1.000 |  |  |  |
| a | analysis balls: arm peak, DEL002 (Delhi) | number of balls in the top 5% (at or above the 95th percentile) | 30 | 3.000 |  |  |  |
| a | analysis balls: arm peak, DEL002 (Delhi) | number of distinct values among the top 5% of balls | 30 | 2.000 |  |  |  |
| a | analysis balls: arm peak, DEL002 (Delhi) | visible ceiling by the stated rule: at least 10% of the balls lie within 2% of the workshop maximum, or at least 3 balls sit exactly at the maximum value (1 = yes, 0 = no) | 30 | 0.000 |  |  |  |
| a | analysis balls: arm peak, LDH001 (Ludhiana) | minimum | 60 | 1286.000 |  |  |  |
| a | analysis balls: arm peak, LDH001 (Ludhiana) | median | 60 | 2451.000 |  |  |  |
| a | analysis balls: arm peak, LDH001 (Ludhiana) | 95th percentile | 60 | 2993.200 |  |  |  |
| a | analysis balls: arm peak, LDH001 (Ludhiana) | 99th percentile | 60 | 3025.830 |  |  |  |
| a | analysis balls: arm peak, LDH001 (Ludhiana) | maximum | 60 | 3063.000 |  |  |  |
| a | analysis balls: arm peak, LDH001 (Ludhiana) | median as a share of the maximum | 60 | 0.800 |  |  |  |
| a | analysis balls: arm peak, LDH001 (Ludhiana) | share of balls within 2% of the workshop maximum (at or above 0.98 x maximum) | 60 | 0.017 |  |  |  |
| a | analysis balls: arm peak, LDH001 (Ludhiana) | number of balls exactly at the maximum | 60 | 1.000 |  |  |  |
| a | analysis balls: arm peak, LDH001 (Ludhiana) | number of balls in the top 5% (at or above the 95th percentile) | 60 | 3.000 |  |  |  |
| a | analysis balls: arm peak, LDH001 (Ludhiana) | number of distinct values among the top 5% of balls | 60 | 3.000 |  |  |  |
| a | analysis balls: arm peak, LDH001 (Ludhiana) | visible ceiling by the stated rule: at least 10% of the balls lie within 2% of the workshop maximum, or at least 3 balls sit exactly at the maximum value (1 = yes, 0 = no) | 60 | 0.000 |  |  |  |
| a | analysis balls: arm peak, RAI001 (Raipur) | minimum | 48 | 788.000 |  |  |  |
| a | analysis balls: arm peak, RAI001 (Raipur) | median | 48 | 1376.500 |  |  |  |
| a | analysis balls: arm peak, RAI001 (Raipur) | 95th percentile | 48 | 1718.850 |  |  |  |
| a | analysis balls: arm peak, RAI001 (Raipur) | 99th percentile | 48 | 1767.620 |  |  |  |
| a | analysis balls: arm peak, RAI001 (Raipur) | maximum | 48 | 1793.000 |  |  |  |
| a | analysis balls: arm peak, RAI001 (Raipur) | median as a share of the maximum | 48 | 0.768 |  |  |  |
| a | analysis balls: arm peak, RAI001 (Raipur) | share of balls within 2% of the workshop maximum (at or above 0.98 x maximum) | 48 | 0.021 |  |  |  |
| a | analysis balls: arm peak, RAI001 (Raipur) | number of balls exactly at the maximum | 48 | 1.000 |  |  |  |
| a | analysis balls: arm peak, RAI001 (Raipur) | number of balls in the top 5% (at or above the 95th percentile) | 48 | 3.000 |  |  |  |
| a | analysis balls: arm peak, RAI001 (Raipur) | number of distinct values among the top 5% of balls | 48 | 3.000 |  |  |  |
| a | analysis balls: arm peak, RAI001 (Raipur) | visible ceiling by the stated rule: at least 10% of the balls lie within 2% of the workshop maximum, or at least 3 balls sit exactly at the maximum value (1 = yes, 0 = no) | 48 | 0.000 |  |  |  |
| a | all suit rows, four workshops: hip peak, BLR001 (Bengaluru) | minimum | 225 | 80.000 |  |  |  |
| a | all suit rows, four workshops: hip peak, BLR001 (Bengaluru) | median | 225 | 757.000 |  |  |  |
| a | all suit rows, four workshops: hip peak, BLR001 (Bengaluru) | 95th percentile | 225 | 1223.400 |  |  |  |
| a | all suit rows, four workshops: hip peak, BLR001 (Bengaluru) | 99th percentile | 225 | 1499.800 |  |  |  |
| a | all suit rows, four workshops: hip peak, BLR001 (Bengaluru) | maximum | 225 | 1683.000 |  |  |  |
| a | all suit rows, four workshops: hip peak, BLR001 (Bengaluru) | median as a share of the maximum | 225 | 0.450 |  |  |  |
| a | all suit rows, four workshops: hip peak, BLR001 (Bengaluru) | share of balls within 2% of the workshop maximum (at or above 0.98 x maximum) | 225 | 0.004 |  |  |  |
| a | all suit rows, four workshops: hip peak, BLR001 (Bengaluru) | number of balls exactly at the maximum | 225 | 1.000 |  |  |  |
| a | all suit rows, four workshops: hip peak, BLR001 (Bengaluru) | number of balls in the top 5% (at or above the 95th percentile) | 225 | 12.000 |  |  |  |
| a | all suit rows, four workshops: hip peak, BLR001 (Bengaluru) | number of distinct values among the top 5% of balls | 225 | 12.000 |  |  |  |
| a | all suit rows, four workshops: hip peak, BLR001 (Bengaluru) | visible ceiling by the stated rule: at least 10% of the balls lie within 2% of the workshop maximum, or at least 3 balls sit exactly at the maximum value (1 = yes, 0 = no) | 225 | 0.000 |  |  |  |
| a | all suit rows, four workshops: hip peak, DEL002 (Delhi) | minimum | 65 | 280.000 |  |  |  |
| a | all suit rows, four workshops: hip peak, DEL002 (Delhi) | median | 65 | 752.000 |  |  |  |
| a | all suit rows, four workshops: hip peak, DEL002 (Delhi) | 95th percentile | 65 | 1386.000 |  |  |  |
| a | all suit rows, four workshops: hip peak, DEL002 (Delhi) | 99th percentile | 65 | 1583.840 |  |  |  |
| a | all suit rows, four workshops: hip peak, DEL002 (Delhi) | maximum | 65 | 1772.000 |  |  |  |
| a | all suit rows, four workshops: hip peak, DEL002 (Delhi) | median as a share of the maximum | 65 | 0.424 |  |  |  |
| a | all suit rows, four workshops: hip peak, DEL002 (Delhi) | share of balls within 2% of the workshop maximum (at or above 0.98 x maximum) | 65 | 0.015 |  |  |  |
| a | all suit rows, four workshops: hip peak, DEL002 (Delhi) | number of balls exactly at the maximum | 65 | 1.000 |  |  |  |
| a | all suit rows, four workshops: hip peak, DEL002 (Delhi) | number of balls in the top 5% (at or above the 95th percentile) | 65 | 4.000 |  |  |  |
| a | all suit rows, four workshops: hip peak, DEL002 (Delhi) | number of distinct values among the top 5% of balls | 65 | 4.000 |  |  |  |
| a | all suit rows, four workshops: hip peak, DEL002 (Delhi) | visible ceiling by the stated rule: at least 10% of the balls lie within 2% of the workshop maximum, or at least 3 balls sit exactly at the maximum value (1 = yes, 0 = no) | 65 | 0.000 |  |  |  |
| a | all suit rows, four workshops: hip peak, LDH001 (Ludhiana) | minimum | 84 | 475.000 |  |  |  |
| a | all suit rows, four workshops: hip peak, LDH001 (Ludhiana) | median | 84 | 820.000 |  |  |  |
| a | all suit rows, four workshops: hip peak, LDH001 (Ludhiana) | 95th percentile | 84 | 1066.150 |  |  |  |
| a | all suit rows, four workshops: hip peak, LDH001 (Ludhiana) | 99th percentile | 84 | 1118.480 |  |  |  |
| a | all suit rows, four workshops: hip peak, LDH001 (Ludhiana) | maximum | 84 | 1238.000 |  |  |  |
| a | all suit rows, four workshops: hip peak, LDH001 (Ludhiana) | median as a share of the maximum | 84 | 0.662 |  |  |  |
| a | all suit rows, four workshops: hip peak, LDH001 (Ludhiana) | share of balls within 2% of the workshop maximum (at or above 0.98 x maximum) | 84 | 0.012 |  |  |  |
| a | all suit rows, four workshops: hip peak, LDH001 (Ludhiana) | number of balls exactly at the maximum | 84 | 1.000 |  |  |  |
| a | all suit rows, four workshops: hip peak, LDH001 (Ludhiana) | number of balls in the top 5% (at or above the 95th percentile) | 84 | 5.000 |  |  |  |
| a | all suit rows, four workshops: hip peak, LDH001 (Ludhiana) | number of distinct values among the top 5% of balls | 84 | 5.000 |  |  |  |
| a | all suit rows, four workshops: hip peak, LDH001 (Ludhiana) | visible ceiling by the stated rule: at least 10% of the balls lie within 2% of the workshop maximum, or at least 3 balls sit exactly at the maximum value (1 = yes, 0 = no) | 84 | 0.000 |  |  |  |
| a | all suit rows, four workshops: hip peak, RAI001 (Raipur) | minimum | 89 | 374.000 |  |  |  |
| a | all suit rows, four workshops: hip peak, RAI001 (Raipur) | median | 89 | 670.000 |  |  |  |
| a | all suit rows, four workshops: hip peak, RAI001 (Raipur) | 95th percentile | 89 | 993.600 |  |  |  |
| a | all suit rows, four workshops: hip peak, RAI001 (Raipur) | 99th percentile | 89 | 1089.000 |  |  |  |
| a | all suit rows, four workshops: hip peak, RAI001 (Raipur) | maximum | 89 | 1111.000 |  |  |  |
| a | all suit rows, four workshops: hip peak, RAI001 (Raipur) | median as a share of the maximum | 89 | 0.603 |  |  |  |
| a | all suit rows, four workshops: hip peak, RAI001 (Raipur) | share of balls within 2% of the workshop maximum (at or above 0.98 x maximum) | 89 | 0.011 |  |  |  |
| a | all suit rows, four workshops: hip peak, RAI001 (Raipur) | number of balls exactly at the maximum | 89 | 1.000 |  |  |  |
| a | all suit rows, four workshops: hip peak, RAI001 (Raipur) | number of balls in the top 5% (at or above the 95th percentile) | 89 | 5.000 |  |  |  |
| a | all suit rows, four workshops: hip peak, RAI001 (Raipur) | number of distinct values among the top 5% of balls | 89 | 5.000 |  |  |  |
| a | all suit rows, four workshops: hip peak, RAI001 (Raipur) | visible ceiling by the stated rule: at least 10% of the balls lie within 2% of the workshop maximum, or at least 3 balls sit exactly at the maximum value (1 = yes, 0 = no) | 89 | 0.000 |  |  |  |
| a | all suit rows, four workshops: back peak, BLR001 (Bengaluru) | minimum | 225 | 254.000 |  |  |  |
| a | all suit rows, four workshops: back peak, BLR001 (Bengaluru) | median | 225 | 700.000 |  |  |  |
| a | all suit rows, four workshops: back peak, BLR001 (Bengaluru) | 95th percentile | 225 | 1188.400 |  |  |  |
| a | all suit rows, four workshops: back peak, BLR001 (Bengaluru) | 99th percentile | 225 | 1489.080 |  |  |  |
| a | all suit rows, four workshops: back peak, BLR001 (Bengaluru) | maximum | 225 | 1650.000 |  |  |  |
| a | all suit rows, four workshops: back peak, BLR001 (Bengaluru) | median as a share of the maximum | 225 | 0.424 |  |  |  |
| a | all suit rows, four workshops: back peak, BLR001 (Bengaluru) | share of balls within 2% of the workshop maximum (at or above 0.98 x maximum) | 225 | 0.004 |  |  |  |
| a | all suit rows, four workshops: back peak, BLR001 (Bengaluru) | number of balls exactly at the maximum | 225 | 1.000 |  |  |  |
| a | all suit rows, four workshops: back peak, BLR001 (Bengaluru) | number of balls in the top 5% (at or above the 95th percentile) | 225 | 12.000 |  |  |  |
| a | all suit rows, four workshops: back peak, BLR001 (Bengaluru) | number of distinct values among the top 5% of balls | 225 | 12.000 |  |  |  |
| a | all suit rows, four workshops: back peak, BLR001 (Bengaluru) | visible ceiling by the stated rule: at least 10% of the balls lie within 2% of the workshop maximum, or at least 3 balls sit exactly at the maximum value (1 = yes, 0 = no) | 225 | 0.000 |  |  |  |
| a | all suit rows, four workshops: back peak, DEL002 (Delhi) | minimum | 65 | 194.000 |  |  |  |
| a | all suit rows, four workshops: back peak, DEL002 (Delhi) | median | 65 | 798.000 |  |  |  |
| a | all suit rows, four workshops: back peak, DEL002 (Delhi) | 95th percentile | 65 | 1462.000 |  |  |  |
| a | all suit rows, four workshops: back peak, DEL002 (Delhi) | 99th percentile | 65 | 1538.400 |  |  |  |
| a | all suit rows, four workshops: back peak, DEL002 (Delhi) | maximum | 65 | 1564.000 |  |  |  |
| a | all suit rows, four workshops: back peak, DEL002 (Delhi) | median as a share of the maximum | 65 | 0.510 |  |  |  |
| a | all suit rows, four workshops: back peak, DEL002 (Delhi) | share of balls within 2% of the workshop maximum (at or above 0.98 x maximum) | 65 | 0.015 |  |  |  |
| a | all suit rows, four workshops: back peak, DEL002 (Delhi) | number of balls exactly at the maximum | 65 | 1.000 |  |  |  |
| a | all suit rows, four workshops: back peak, DEL002 (Delhi) | number of balls in the top 5% (at or above the 95th percentile) | 65 | 4.000 |  |  |  |
| a | all suit rows, four workshops: back peak, DEL002 (Delhi) | number of distinct values among the top 5% of balls | 65 | 4.000 |  |  |  |
| a | all suit rows, four workshops: back peak, DEL002 (Delhi) | visible ceiling by the stated rule: at least 10% of the balls lie within 2% of the workshop maximum, or at least 3 balls sit exactly at the maximum value (1 = yes, 0 = no) | 65 | 0.000 |  |  |  |
| a | all suit rows, four workshops: back peak, LDH001 (Ludhiana) | minimum | 84 | 496.000 |  |  |  |
| a | all suit rows, four workshops: back peak, LDH001 (Ludhiana) | median | 84 | 888.500 |  |  |  |
| a | all suit rows, four workshops: back peak, LDH001 (Ludhiana) | 95th percentile | 84 | 1188.500 |  |  |  |
| a | all suit rows, four workshops: back peak, LDH001 (Ludhiana) | 99th percentile | 84 | 1337.280 |  |  |  |
| a | all suit rows, four workshops: back peak, LDH001 (Ludhiana) | maximum | 84 | 1407.000 |  |  |  |
| a | all suit rows, four workshops: back peak, LDH001 (Ludhiana) | median as a share of the maximum | 84 | 0.631 |  |  |  |
| a | all suit rows, four workshops: back peak, LDH001 (Ludhiana) | share of balls within 2% of the workshop maximum (at or above 0.98 x maximum) | 84 | 0.012 |  |  |  |
| a | all suit rows, four workshops: back peak, LDH001 (Ludhiana) | number of balls exactly at the maximum | 84 | 1.000 |  |  |  |
| a | all suit rows, four workshops: back peak, LDH001 (Ludhiana) | number of balls in the top 5% (at or above the 95th percentile) | 84 | 5.000 |  |  |  |
| a | all suit rows, four workshops: back peak, LDH001 (Ludhiana) | number of distinct values among the top 5% of balls | 84 | 5.000 |  |  |  |
| a | all suit rows, four workshops: back peak, LDH001 (Ludhiana) | visible ceiling by the stated rule: at least 10% of the balls lie within 2% of the workshop maximum, or at least 3 balls sit exactly at the maximum value (1 = yes, 0 = no) | 84 | 0.000 |  |  |  |
| a | all suit rows, four workshops: back peak, RAI001 (Raipur) | minimum | 89 | 254.000 |  |  |  |
| a | all suit rows, four workshops: back peak, RAI001 (Raipur) | median | 89 | 807.000 |  |  |  |
| a | all suit rows, four workshops: back peak, RAI001 (Raipur) | 95th percentile | 89 | 1590.400 |  |  |  |
| a | all suit rows, four workshops: back peak, RAI001 (Raipur) | 99th percentile | 89 | 1754.080 |  |  |  |
| a | all suit rows, four workshops: back peak, RAI001 (Raipur) | maximum | 89 | 1762.000 |  |  |  |
| a | all suit rows, four workshops: back peak, RAI001 (Raipur) | median as a share of the maximum | 89 | 0.458 |  |  |  |
| a | all suit rows, four workshops: back peak, RAI001 (Raipur) | share of balls within 2% of the workshop maximum (at or above 0.98 x maximum) | 89 | 0.022 |  |  |  |
| a | all suit rows, four workshops: back peak, RAI001 (Raipur) | number of balls exactly at the maximum | 89 | 1.000 |  |  |  |
| a | all suit rows, four workshops: back peak, RAI001 (Raipur) | number of balls in the top 5% (at or above the 95th percentile) | 89 | 5.000 |  |  |  |
| a | all suit rows, four workshops: back peak, RAI001 (Raipur) | number of distinct values among the top 5% of balls | 89 | 5.000 |  |  |  |
| a | all suit rows, four workshops: back peak, RAI001 (Raipur) | visible ceiling by the stated rule: at least 10% of the balls lie within 2% of the workshop maximum, or at least 3 balls sit exactly at the maximum value (1 = yes, 0 = no) | 89 | 0.000 |  |  |  |
| a | all suit rows, four workshops: shoulder peak, BLR001 (Bengaluru) | minimum | 225 | 330.000 |  |  |  |
| a | all suit rows, four workshops: shoulder peak, BLR001 (Bengaluru) | median | 225 | 1151.000 |  |  |  |
| a | all suit rows, four workshops: shoulder peak, BLR001 (Bengaluru) | 95th percentile | 225 | 1807.000 |  |  |  |
| a | all suit rows, four workshops: shoulder peak, BLR001 (Bengaluru) | 99th percentile | 225 | 1948.920 |  |  |  |
| a | all suit rows, four workshops: shoulder peak, BLR001 (Bengaluru) | maximum | 225 | 2121.000 |  |  |  |
| a | all suit rows, four workshops: shoulder peak, BLR001 (Bengaluru) | median as a share of the maximum | 225 | 0.543 |  |  |  |
| a | all suit rows, four workshops: shoulder peak, BLR001 (Bengaluru) | share of balls within 2% of the workshop maximum (at or above 0.98 x maximum) | 225 | 0.004 |  |  |  |
| a | all suit rows, four workshops: shoulder peak, BLR001 (Bengaluru) | number of balls exactly at the maximum | 225 | 1.000 |  |  |  |
| a | all suit rows, four workshops: shoulder peak, BLR001 (Bengaluru) | number of balls in the top 5% (at or above the 95th percentile) | 225 | 12.000 |  |  |  |
| a | all suit rows, four workshops: shoulder peak, BLR001 (Bengaluru) | number of distinct values among the top 5% of balls | 225 | 12.000 |  |  |  |
| a | all suit rows, four workshops: shoulder peak, BLR001 (Bengaluru) | visible ceiling by the stated rule: at least 10% of the balls lie within 2% of the workshop maximum, or at least 3 balls sit exactly at the maximum value (1 = yes, 0 = no) | 225 | 0.000 |  |  |  |
| a | all suit rows, four workshops: shoulder peak, DEL002 (Delhi) | minimum | 65 | 273.000 |  |  |  |
| a | all suit rows, four workshops: shoulder peak, DEL002 (Delhi) | median | 65 | 691.000 |  |  |  |
| a | all suit rows, four workshops: shoulder peak, DEL002 (Delhi) | 95th percentile | 65 | 1224.000 |  |  |  |
| a | all suit rows, four workshops: shoulder peak, DEL002 (Delhi) | 99th percentile | 65 | 1461.720 |  |  |  |
| a | all suit rows, four workshops: shoulder peak, DEL002 (Delhi) | maximum | 65 | 1575.000 |  |  |  |
| a | all suit rows, four workshops: shoulder peak, DEL002 (Delhi) | median as a share of the maximum | 65 | 0.439 |  |  |  |
| a | all suit rows, four workshops: shoulder peak, DEL002 (Delhi) | share of balls within 2% of the workshop maximum (at or above 0.98 x maximum) | 65 | 0.015 |  |  |  |
| a | all suit rows, four workshops: shoulder peak, DEL002 (Delhi) | number of balls exactly at the maximum | 65 | 1.000 |  |  |  |
| a | all suit rows, four workshops: shoulder peak, DEL002 (Delhi) | number of balls in the top 5% (at or above the 95th percentile) | 65 | 4.000 |  |  |  |
| a | all suit rows, four workshops: shoulder peak, DEL002 (Delhi) | number of distinct values among the top 5% of balls | 65 | 4.000 |  |  |  |
| a | all suit rows, four workshops: shoulder peak, DEL002 (Delhi) | visible ceiling by the stated rule: at least 10% of the balls lie within 2% of the workshop maximum, or at least 3 balls sit exactly at the maximum value (1 = yes, 0 = no) | 65 | 0.000 |  |  |  |
| a | all suit rows, four workshops: shoulder peak, LDH001 (Ludhiana) | minimum | 84 | 785.000 |  |  |  |
| a | all suit rows, four workshops: shoulder peak, LDH001 (Ludhiana) | median | 84 | 1133.000 |  |  |  |
| a | all suit rows, four workshops: shoulder peak, LDH001 (Ludhiana) | 95th percentile | 84 | 1766.950 |  |  |  |
| a | all suit rows, four workshops: shoulder peak, LDH001 (Ludhiana) | 99th percentile | 84 | 1881.610 |  |  |  |
| a | all suit rows, four workshops: shoulder peak, LDH001 (Ludhiana) | maximum | 84 | 1992.000 |  |  |  |
| a | all suit rows, four workshops: shoulder peak, LDH001 (Ludhiana) | median as a share of the maximum | 84 | 0.569 |  |  |  |
| a | all suit rows, four workshops: shoulder peak, LDH001 (Ludhiana) | share of balls within 2% of the workshop maximum (at or above 0.98 x maximum) | 84 | 0.012 |  |  |  |
| a | all suit rows, four workshops: shoulder peak, LDH001 (Ludhiana) | number of balls exactly at the maximum | 84 | 1.000 |  |  |  |
| a | all suit rows, four workshops: shoulder peak, LDH001 (Ludhiana) | number of balls in the top 5% (at or above the 95th percentile) | 84 | 5.000 |  |  |  |
| a | all suit rows, four workshops: shoulder peak, LDH001 (Ludhiana) | number of distinct values among the top 5% of balls | 84 | 5.000 |  |  |  |
| a | all suit rows, four workshops: shoulder peak, LDH001 (Ludhiana) | visible ceiling by the stated rule: at least 10% of the balls lie within 2% of the workshop maximum, or at least 3 balls sit exactly at the maximum value (1 = yes, 0 = no) | 84 | 0.000 |  |  |  |
| a | all suit rows, four workshops: shoulder peak, RAI001 (Raipur) | minimum | 89 | 318.000 |  |  |  |
| a | all suit rows, four workshops: shoulder peak, RAI001 (Raipur) | median | 89 | 960.000 |  |  |  |
| a | all suit rows, four workshops: shoulder peak, RAI001 (Raipur) | 95th percentile | 89 | 1584.600 |  |  |  |
| a | all suit rows, four workshops: shoulder peak, RAI001 (Raipur) | 99th percentile | 89 | 1718.640 |  |  |  |
| a | all suit rows, four workshops: shoulder peak, RAI001 (Raipur) | maximum | 89 | 1760.000 |  |  |  |
| a | all suit rows, four workshops: shoulder peak, RAI001 (Raipur) | median as a share of the maximum | 89 | 0.545 |  |  |  |
| a | all suit rows, four workshops: shoulder peak, RAI001 (Raipur) | share of balls within 2% of the workshop maximum (at or above 0.98 x maximum) | 89 | 0.011 |  |  |  |
| a | all suit rows, four workshops: shoulder peak, RAI001 (Raipur) | number of balls exactly at the maximum | 89 | 1.000 |  |  |  |
| a | all suit rows, four workshops: shoulder peak, RAI001 (Raipur) | number of balls in the top 5% (at or above the 95th percentile) | 89 | 5.000 |  |  |  |
| a | all suit rows, four workshops: shoulder peak, RAI001 (Raipur) | number of distinct values among the top 5% of balls | 89 | 5.000 |  |  |  |
| a | all suit rows, four workshops: shoulder peak, RAI001 (Raipur) | visible ceiling by the stated rule: at least 10% of the balls lie within 2% of the workshop maximum, or at least 3 balls sit exactly at the maximum value (1 = yes, 0 = no) | 89 | 0.000 |  |  |  |
| a | all suit rows, four workshops: arm peak, BLR001 (Bengaluru) | minimum | 225 | 1045.000 |  |  |  |
| a | all suit rows, four workshops: arm peak, BLR001 (Bengaluru) | median | 225 | 2636.000 |  |  |  |
| a | all suit rows, four workshops: arm peak, BLR001 (Bengaluru) | 95th percentile | 225 | 3063.800 |  |  |  |
| a | all suit rows, four workshops: arm peak, BLR001 (Bengaluru) | 99th percentile | 225 | 3133.560 |  |  |  |
| a | all suit rows, four workshops: arm peak, BLR001 (Bengaluru) | maximum | 225 | 3155.000 |  |  |  |
| a | all suit rows, four workshops: arm peak, BLR001 (Bengaluru) | median as a share of the maximum | 225 | 0.835 |  |  |  |
| a | all suit rows, four workshops: arm peak, BLR001 (Bengaluru) | share of balls within 2% of the workshop maximum (at or above 0.98 x maximum) | 225 | 0.027 |  |  |  |
| a | all suit rows, four workshops: arm peak, BLR001 (Bengaluru) | number of balls exactly at the maximum | 225 | 1.000 |  |  |  |
| a | all suit rows, four workshops: arm peak, BLR001 (Bengaluru) | number of balls in the top 5% (at or above the 95th percentile) | 225 | 12.000 |  |  |  |
| a | all suit rows, four workshops: arm peak, BLR001 (Bengaluru) | number of distinct values among the top 5% of balls | 225 | 10.000 |  |  |  |
| a | all suit rows, four workshops: arm peak, BLR001 (Bengaluru) | visible ceiling by the stated rule: at least 10% of the balls lie within 2% of the workshop maximum, or at least 3 balls sit exactly at the maximum value (1 = yes, 0 = no) | 225 | 0.000 |  |  |  |
| a | all suit rows, four workshops: arm peak, DEL002 (Delhi) | minimum | 65 | 294.000 |  |  |  |
| a | all suit rows, four workshops: arm peak, DEL002 (Delhi) | median | 65 | 1678.000 |  |  |  |
| a | all suit rows, four workshops: arm peak, DEL002 (Delhi) | 95th percentile | 65 | 1789.400 |  |  |  |
| a | all suit rows, four workshops: arm peak, DEL002 (Delhi) | 99th percentile | 65 | 1816.880 |  |  |  |
| a | all suit rows, four workshops: arm peak, DEL002 (Delhi) | maximum | 65 | 1822.000 |  |  |  |
| a | all suit rows, four workshops: arm peak, DEL002 (Delhi) | median as a share of the maximum | 65 | 0.921 |  |  |  |
| a | all suit rows, four workshops: arm peak, DEL002 (Delhi) | share of balls within 2% of the workshop maximum (at or above 0.98 x maximum) | 65 | 0.062 |  |  |  |
| a | all suit rows, four workshops: arm peak, DEL002 (Delhi) | number of balls exactly at the maximum | 65 | 1.000 |  |  |  |
| a | all suit rows, four workshops: arm peak, DEL002 (Delhi) | number of balls in the top 5% (at or above the 95th percentile) | 65 | 4.000 |  |  |  |
| a | all suit rows, four workshops: arm peak, DEL002 (Delhi) | number of distinct values among the top 5% of balls | 65 | 4.000 |  |  |  |
| a | all suit rows, four workshops: arm peak, DEL002 (Delhi) | visible ceiling by the stated rule: at least 10% of the balls lie within 2% of the workshop maximum, or at least 3 balls sit exactly at the maximum value (1 = yes, 0 = no) | 65 | 0.000 |  |  |  |
| a | all suit rows, four workshops: arm peak, LDH001 (Ludhiana) | minimum | 84 | 1286.000 |  |  |  |
| a | all suit rows, four workshops: arm peak, LDH001 (Ludhiana) | median | 84 | 2512.000 |  |  |  |
| a | all suit rows, four workshops: arm peak, LDH001 (Ludhiana) | 95th percentile | 84 | 3047.050 |  |  |  |
| a | all suit rows, four workshops: arm peak, LDH001 (Ludhiana) | 99th percentile | 84 | 3083.590 |  |  |  |
| a | all suit rows, four workshops: arm peak, LDH001 (Ludhiana) | maximum | 84 | 3106.000 |  |  |  |
| a | all suit rows, four workshops: arm peak, LDH001 (Ludhiana) | median as a share of the maximum | 84 | 0.809 |  |  |  |
| a | all suit rows, four workshops: arm peak, LDH001 (Ludhiana) | share of balls within 2% of the workshop maximum (at or above 0.98 x maximum) | 84 | 0.060 |  |  |  |
| a | all suit rows, four workshops: arm peak, LDH001 (Ludhiana) | number of balls exactly at the maximum | 84 | 1.000 |  |  |  |
| a | all suit rows, four workshops: arm peak, LDH001 (Ludhiana) | number of balls in the top 5% (at or above the 95th percentile) | 84 | 5.000 |  |  |  |
| a | all suit rows, four workshops: arm peak, LDH001 (Ludhiana) | number of distinct values among the top 5% of balls | 84 | 5.000 |  |  |  |
| a | all suit rows, four workshops: arm peak, LDH001 (Ludhiana) | visible ceiling by the stated rule: at least 10% of the balls lie within 2% of the workshop maximum, or at least 3 balls sit exactly at the maximum value (1 = yes, 0 = no) | 84 | 0.000 |  |  |  |
| a | all suit rows, four workshops: arm peak, RAI001 (Raipur) | minimum | 89 | 788.000 |  |  |  |
| a | all suit rows, four workshops: arm peak, RAI001 (Raipur) | median | 89 | 1497.000 |  |  |  |
| a | all suit rows, four workshops: arm peak, RAI001 (Raipur) | 95th percentile | 89 | 1761.200 |  |  |  |
| a | all suit rows, four workshops: arm peak, RAI001 (Raipur) | 99th percentile | 89 | 1796.480 |  |  |  |
| a | all suit rows, four workshops: arm peak, RAI001 (Raipur) | maximum | 89 | 1822.000 |  |  |  |
| a | all suit rows, four workshops: arm peak, RAI001 (Raipur) | median as a share of the maximum | 89 | 0.822 |  |  |  |
| a | all suit rows, four workshops: arm peak, RAI001 (Raipur) | share of balls within 2% of the workshop maximum (at or above 0.98 x maximum) | 89 | 0.034 |  |  |  |
| a | all suit rows, four workshops: arm peak, RAI001 (Raipur) | number of balls exactly at the maximum | 89 | 1.000 |  |  |  |
| a | all suit rows, four workshops: arm peak, RAI001 (Raipur) | number of balls in the top 5% (at or above the 95th percentile) | 89 | 5.000 |  |  |  |
| a | all suit rows, four workshops: arm peak, RAI001 (Raipur) | number of distinct values among the top 5% of balls | 89 | 5.000 |  |  |  |
| a | all suit rows, four workshops: arm peak, RAI001 (Raipur) | visible ceiling by the stated rule: at least 10% of the balls lie within 2% of the workshop maximum, or at least 3 balls sit exactly at the maximum value (1 = yes, 0 = no) | 89 | 0.000 |  |  |  |
| a | ratio, analysis balls | arm peak maximum, Bengaluru and Ludhiana over Delhi and Raipur |  | 1.732 |  |  |  |
| a | ratio, analysis balls | arm peak maximum, BLR001 over DEL002 |  | 1.732 |  |  |  |
| a | ratio, analysis balls | arm peak maximum, BLR001 over RAI001 |  | 1.760 |  |  |  |
| a | ratio, analysis balls | arm peak maximum, LDH001 over DEL002 |  | 1.681 |  |  |  |
| a | ratio, analysis balls | arm peak maximum, LDH001 over RAI001 |  | 1.708 |  |  |  |
| a | ratio, all suit rows, four workshops | arm peak maximum, Bengaluru and Ludhiana over Delhi and Raipur |  | 1.732 |  |  |  |
| a | ratio, all suit rows, four workshops | arm peak maximum, BLR001 over DEL002 |  | 1.732 |  |  |  |
| a | ratio, all suit rows, four workshops | arm peak maximum, BLR001 over RAI001 |  | 1.732 |  |  |  |
| a | ratio, all suit rows, four workshops | arm peak maximum, LDH001 over DEL002 |  | 1.705 |  |  |  |
| a | ratio, all suit rows, four workshops | arm peak maximum, LDH001 over RAI001 |  | 1.705 |  |  |  |
| a | reference values | square root of 3 |  | 1.732 |  |  |  |
| a | reference values | 2 |  | 2.000 |  |  |  |
| b | Bengaluru (BLR001) | share of balls with hip before arm | 142 | 0.620 | 0.493 | 0.745 |  |
| b | Bengaluru (BLR001) | share of balls with back before arm | 142 | 0.479 | 0.328 | 0.630 |  |
| b | Bengaluru (BLR001) | share of balls with hip before back | 142 | 0.803 | 0.699 | 0.890 |  |
| b | Delhi (DEL002) | share of balls with hip before arm | 30 | 0.567 | 0.375 | 0.857 |  |
| b | Delhi (DEL002) | share of balls with back before arm | 30 | 0.700 | 0.543 | 0.952 |  |
| b | Delhi (DEL002) | share of balls with hip before back | 30 | 0.433 | 0.167 | 0.614 |  |
| b | Ludhiana (LDH001) | share of balls with hip before arm | 60 | 0.583 | 0.311 | 0.915 |  |
| b | Ludhiana (LDH001) | share of balls with back before arm | 60 | 0.500 | 0.239 | 0.787 |  |
| b | Ludhiana (LDH001) | share of balls with hip before back | 60 | 0.883 | 0.786 | 0.962 |  |
| b | Raipur (RAI001) | share of balls with hip before arm | 48 | 0.729 | 0.491 | 0.912 |  |
| b | Raipur (RAI001) | share of balls with back before arm | 48 | 0.500 | 0.321 | 0.639 |  |
| b | Raipur (RAI001) | share of balls with hip before back | 48 | 0.833 | 0.674 | 0.962 |  |
| b | Delhi with Raipur (pair) | share of balls with hip before arm | 78 | 0.667 | 0.493 | 0.833 |  |
| b | Delhi with Raipur (pair) | share of balls with back before arm | 78 | 0.577 | 0.451 | 0.705 |  |
| b | Delhi with Raipur (pair) | share of balls with hip before back | 78 | 0.679 | 0.491 | 0.824 |  |
| b | Bengaluru with Ludhiana (pair) | share of balls with hip before arm | 202 | 0.609 | 0.490 | 0.733 |  |
| b | Bengaluru with Ludhiana (pair) | share of balls with back before arm | 202 | 0.485 | 0.357 | 0.618 |  |
| b | Bengaluru with Ludhiana (pair) | share of balls with hip before back | 202 | 0.827 | 0.747 | 0.894 |  |
| b | all four workshops | share of balls with hip before arm | 280 | 0.625 | 0.524 | 0.728 |  |
| b | all four workshops | share of balls with back before arm | 280 | 0.511 | 0.412 | 0.614 |  |
| b | all four workshops | share of balls with hip before back | 280 | 0.786 | 0.715 | 0.853 |  |
| b | Bengaluru with Ludhiana minus Delhi with Raipur | difference in share of balls with hip before arm | 280 | -0.058 | -0.270 | 0.170 | 0.647 |
| b | Bengaluru with Ludhiana minus Delhi with Raipur | difference in share of balls with back before arm | 280 | -0.092 | -0.287 | 0.099 | 0.464 |
| b | Bengaluru with Ludhiana minus Delhi with Raipur | difference in share of balls with hip before back | 280 | 0.147 | -0.025 | 0.361 | 0.081 |
| b | Bengaluru (BLR001) | arm peak within 5% of the workshop arm ceiling: share of balls with hip before arm, near ceiling (n balls near) | 27 | 0.741 |  |  |  |
| b | Bengaluru (BLR001) | arm peak within 5% of the workshop arm ceiling: share of balls with hip before arm, the rest (n balls rest) | 115 | 0.591 |  |  |  |
| b | Bengaluru (BLR001) | arm peak within 5% of the workshop arm ceiling: difference in share with hip before arm, near ceiling minus the rest | 142 | 0.149 | -0.117 | 0.377 | 0.235 |
| b | Bengaluru (BLR001) | Spearman rho between the arm peak as a share of its workshop ceiling and hip before arm (workshop-centred) | 142 | 0.068 | -0.180 | 0.312 | 0.604 |
| b | Delhi (DEL002) | arm peak within 5% of the workshop arm ceiling: share of balls with hip before arm, near ceiling (n balls near) | 7 | 0.714 |  |  |  |
| b | Delhi (DEL002) | arm peak within 5% of the workshop arm ceiling: share of balls with hip before arm, the rest (n balls rest) | 23 | 0.522 |  |  |  |
| b | Delhi (DEL002) | arm peak within 5% of the workshop arm ceiling: difference in share with hip before arm, near ceiling minus the rest | 30 | 0.193 | -0.560 | 0.620 | 0.647 |
| b | Delhi (DEL002) | Spearman rho between the arm peak as a share of its workshop ceiling and hip before arm (workshop-centred) | 30 | 0.128 | -0.454 | 0.599 | 0.716 |
| b | Ludhiana (LDH001) | arm peak within 5% of the workshop arm ceiling: share of balls with hip before arm, near ceiling (n balls near) | 10 | 0.900 |  |  |  |
| b | Ludhiana (LDH001) | arm peak within 5% of the workshop arm ceiling: share of balls with hip before arm, the rest (n balls rest) | 50 | 0.520 |  |  |  |
| b | Ludhiana (LDH001) | arm peak within 5% of the workshop arm ceiling: difference in share with hip before arm, near ceiling minus the rest | 60 | 0.380 | -0.173 | 0.647 | 0.119 |
| b | Ludhiana (LDH001) | Spearman rho between the arm peak as a share of its workshop ceiling and hip before arm (workshop-centred) | 60 | 0.585 | 0.135 | 0.797 | 0.011 |
| b | Raipur (RAI001) | arm peak within 5% of the workshop arm ceiling: share of balls with hip before arm, near ceiling (n balls near) | 4 | 0.750 |  |  |  |
| b | Raipur (RAI001) | arm peak within 5% of the workshop arm ceiling: share of balls with hip before arm, the rest (n balls rest) | 44 | 0.727 |  |  |  |
| b | Raipur (RAI001) | arm peak within 5% of the workshop arm ceiling: difference in share with hip before arm, near ceiling minus the rest | 48 | 0.023 |  |  |  |
| b | Raipur (RAI001) | Spearman rho between the arm peak as a share of its workshop ceiling and hip before arm (workshop-centred) | 48 | -0.007 | -0.484 | 0.519 | 0.995 |
| b | Delhi with Raipur (pair) | arm peak within 5% of the workshop arm ceiling: share of balls with hip before arm, near ceiling (n balls near) | 11 | 0.727 |  |  |  |
| b | Delhi with Raipur (pair) | arm peak within 5% of the workshop arm ceiling: share of balls with hip before arm, the rest (n balls rest) | 67 | 0.657 |  |  |  |
| b | Delhi with Raipur (pair) | arm peak within 5% of the workshop arm ceiling: difference in share with hip before arm, near ceiling minus the rest | 78 | 0.071 | -0.308 | 0.359 | 0.653 |
| b | Delhi with Raipur (pair) | Spearman rho between the arm peak as a share of its workshop ceiling and hip before arm (workshop-centred) | 78 | 0.005 | -0.313 | 0.416 | 0.854 |
| b | Bengaluru with Ludhiana (pair) | arm peak within 5% of the workshop arm ceiling: share of balls with hip before arm, near ceiling (n balls near) | 37 | 0.784 |  |  |  |
| b | Bengaluru with Ludhiana (pair) | arm peak within 5% of the workshop arm ceiling: share of balls with hip before arm, the rest (n balls rest) | 165 | 0.570 |  |  |  |
| b | Bengaluru with Ludhiana (pair) | arm peak within 5% of the workshop arm ceiling: difference in share with hip before arm, near ceiling minus the rest | 202 | 0.214 | -0.013 | 0.399 | 0.068 |
| b | Bengaluru with Ludhiana (pair) | Spearman rho between the arm peak as a share of its workshop ceiling and hip before arm (workshop-centred) | 202 | 0.242 | -0.049 | 0.430 | 0.124 |
| b | Bengaluru (BLR001) | hip peak within 5% of the workshop hip ceiling: share of balls with hip before arm, near ceiling (n balls near) | 1 | 1.000 |  |  |  |
| b | Bengaluru (BLR001) | hip peak within 5% of the workshop hip ceiling: share of balls with hip before arm, the rest (n balls rest) | 141 | 0.617 |  |  |  |
| b | Bengaluru (BLR001) | hip peak within 5% of the workshop hip ceiling: difference in share with hip before arm, near ceiling minus the rest | 142 | 0.383 |  |  |  |
| b | Bengaluru (BLR001) | Spearman rho between the hip peak as a share of its workshop ceiling and hip before arm (workshop-centred) | 142 | 0.078 | -0.231 | 0.369 | 0.601 |
| b | Delhi (DEL002) | hip peak within 5% of the workshop hip ceiling: share of balls with hip before arm, near ceiling (n balls near) | 1 | 0.000 |  |  |  |
| b | Delhi (DEL002) | hip peak within 5% of the workshop hip ceiling: share of balls with hip before arm, the rest (n balls rest) | 29 | 0.586 |  |  |  |
| b | Delhi (DEL002) | hip peak within 5% of the workshop hip ceiling: difference in share with hip before arm, near ceiling minus the rest | 30 | -0.586 |  |  |  |
| b | Delhi (DEL002) | Spearman rho between the hip peak as a share of its workshop ceiling and hip before arm (workshop-centred) | 30 | 0.039 | -0.236 | 0.411 | 0.880 |
| b | Ludhiana (LDH001) | hip peak within 5% of the workshop hip ceiling: share of balls with hip before arm, near ceiling (n balls near) | 1 | 1.000 |  |  |  |
| b | Ludhiana (LDH001) | hip peak within 5% of the workshop hip ceiling: share of balls with hip before arm, the rest (n balls rest) | 59 | 0.576 |  |  |  |
| b | Ludhiana (LDH001) | hip peak within 5% of the workshop hip ceiling: difference in share with hip before arm, near ceiling minus the rest | 60 | 0.424 |  |  |  |
| b | Ludhiana (LDH001) | Spearman rho between the hip peak as a share of its workshop ceiling and hip before arm (workshop-centred) | 60 | 0.458 | 0.034 | 0.696 | 0.037 |
| b | Raipur (RAI001) | hip peak within 5% of the workshop hip ceiling: share of balls with hip before arm, near ceiling (n balls near) | 1 | 0.000 |  |  |  |
| b | Raipur (RAI001) | hip peak within 5% of the workshop hip ceiling: share of balls with hip before arm, the rest (n balls rest) | 47 | 0.745 |  |  |  |
| b | Raipur (RAI001) | hip peak within 5% of the workshop hip ceiling: difference in share with hip before arm, near ceiling minus the rest | 48 | -0.745 |  |  |  |
| b | Raipur (RAI001) | Spearman rho between the hip peak as a share of its workshop ceiling and hip before arm (workshop-centred) | 48 | -0.007 | -0.439 | 0.441 | 0.941 |
| b | Delhi with Raipur (pair) | hip peak within 5% of the workshop hip ceiling: share of balls with hip before arm, near ceiling (n balls near) | 2 | 0.000 |  |  |  |
| b | Delhi with Raipur (pair) | hip peak within 5% of the workshop hip ceiling: share of balls with hip before arm, the rest (n balls rest) | 76 | 0.684 |  |  |  |
| b | Delhi with Raipur (pair) | hip peak within 5% of the workshop hip ceiling: difference in share with hip before arm, near ceiling minus the rest | 78 | -0.684 |  |  |  |
| b | Delhi with Raipur (pair) | Spearman rho between the hip peak as a share of its workshop ceiling and hip before arm (workshop-centred) | 78 | -0.012 | -0.213 | 0.279 | 0.846 |
| b | Bengaluru with Ludhiana (pair) | hip peak within 5% of the workshop hip ceiling: share of balls with hip before arm, near ceiling (n balls near) | 2 | 1.000 |  |  |  |
| b | Bengaluru with Ludhiana (pair) | hip peak within 5% of the workshop hip ceiling: share of balls with hip before arm, the rest (n balls rest) | 200 | 0.605 |  |  |  |
| b | Bengaluru with Ludhiana (pair) | hip peak within 5% of the workshop hip ceiling: difference in share with hip before arm, near ceiling minus the rest | 202 | 0.395 |  |  |  |
| b | Bengaluru with Ludhiana (pair) | Spearman rho between the hip peak as a share of its workshop ceiling and hip before arm (workshop-centred) | 202 | 0.192 | -0.125 | 0.387 | 0.273 |
| c | Delhi with Raipur (pair) | bowlers with 4 or more balls | 9 | 9.000 |  |  |  |
| c | Delhi with Raipur (pair) | bowlers always hip first | 9 | 2.000 |  |  |  |
| c | Delhi with Raipur (pair) | always hip first: median arm peak as a share of its workshop ceiling (balls of these bowlers) | 14 | 0.797 |  |  |  |
| c | Delhi with Raipur (pair) | always hip first: share of balls with the arm peak within 5% of its workshop ceiling | 14 | 0.000 |  |  |  |
| c | Delhi with Raipur (pair) | bowlers always arm first | 9 | 1.000 |  |  |  |
| c | Delhi with Raipur (pair) | always arm first: median arm peak as a share of its workshop ceiling (balls of these bowlers) | 5 | 0.938 |  |  |  |
| c | Delhi with Raipur (pair) | always arm first: share of balls with the arm peak within 5% of its workshop ceiling | 5 | 0.200 |  |  |  |
| c | Delhi with Raipur (pair) | bowlers changes | 9 | 6.000 |  |  |  |
| c | Delhi with Raipur (pair) | changes: median arm peak as a share of its workshop ceiling (balls of these bowlers) | 51 | 0.835 |  |  |  |
| c | Delhi with Raipur (pair) | changes: share of balls with the arm peak within 5% of its workshop ceiling | 51 | 0.137 |  |  |  |
| c | Bengaluru with Ludhiana (pair) | bowlers with 4 or more balls | 31 | 31.000 |  |  |  |
| c | Bengaluru with Ludhiana (pair) | bowlers always hip first | 31 | 11.000 |  |  |  |
| c | Bengaluru with Ludhiana (pair) | always hip first: median arm peak as a share of its workshop ceiling (balls of these bowlers) | 69 | 0.893 |  |  |  |
| c | Bengaluru with Ludhiana (pair) | always hip first: share of balls with the arm peak within 5% of its workshop ceiling | 69 | 0.232 |  |  |  |
| c | Bengaluru with Ludhiana (pair) | bowlers always arm first | 31 | 2.000 |  |  |  |
| c | Bengaluru with Ludhiana (pair) | always arm first: median arm peak as a share of its workshop ceiling (balls of these bowlers) | 9 | 0.901 |  |  |  |
| c | Bengaluru with Ludhiana (pair) | always arm first: share of balls with the arm peak within 5% of its workshop ceiling | 9 | 0.333 |  |  |  |
| c | Bengaluru with Ludhiana (pair) | bowlers changes | 31 | 18.000 |  |  |  |
| c | Bengaluru with Ludhiana (pair) | changes: median arm peak as a share of its workshop ceiling (balls of these bowlers) | 121 | 0.797 |  |  |  |
| c | Bengaluru with Ludhiana (pair) | changes: share of balls with the arm peak within 5% of its workshop ceiling | 121 | 0.140 |  |  |  |
| c | all four workshops | bowlers with 4 or more balls | 40 | 40.000 |  |  |  |
| c | all four workshops | bowlers always hip first | 40 | 13.000 |  |  |  |
| c | all four workshops | always hip first: median arm peak as a share of its workshop ceiling (balls of these bowlers) | 83 | 0.876 |  |  |  |
| c | all four workshops | always hip first: share of balls with the arm peak within 5% of its workshop ceiling | 83 | 0.193 |  |  |  |
| c | all four workshops | bowlers always arm first | 40 | 3.000 |  |  |  |
| c | all four workshops | always arm first: median arm peak as a share of its workshop ceiling (balls of these bowlers) | 14 | 0.903 |  |  |  |
| c | all four workshops | always arm first: share of balls with the arm peak within 5% of its workshop ceiling | 14 | 0.286 |  |  |  |
| c | all four workshops | bowlers changes | 40 | 24.000 |  |  |  |
| c | all four workshops | changes: median arm peak as a share of its workshop ceiling (balls of these bowlers) | 172 | 0.804 |  |  |  |
| c | all four workshops | changes: share of balls with the arm peak within 5% of its workshop ceiling | 172 | 0.140 |  |  |  |
| e | bowlers with 4 or more balls | Spearman rho of minus log10 of the exact two-sided binomial probability of the bowler's hip-before-arm count against the pooled share in the bowler's workshop with bowler mean ball speed (workshop-centred) | 40 | 0.213 | -0.197 | 0.582 | 0.187 |
| e | bowlers with 4 or more balls | Spearman rho of empirical-Bayes shrunken share of balls with hip before arm, distance from one half with bowler mean ball speed (workshop-centred) | 40 | 0.507 | 0.194 | 0.743 | 0.001 |
| e | bowlers with 4 or more balls | comparison: Spearman rho of C1 with bowler mean ball speed (workshop-centred) | 40 | 0.483 |  |  |  |
| g | all four workshops: matched (app speed present) | suit rows before the two rules | 289 | 289.000 |  |  |  |
| g | all four workshops: matched (app speed present) | removed by the approach-speed rule (run-up or stride speed outside 3 to 9 m/s) | 289 | 2.000 |  |  |  |
| g | all four workshops: matched (app speed present) | removed by the flight-time rule (largest run-up flight time above 1000 ms), applied after the approach-speed rule | 287 | 7.000 |  |  |  |
| g | all four workshops: matched (app speed present) | rows kept after the two rules | 289 | 280.000 |  |  |  |
| g | all four workshops: matched (app speed present) | rows with jump-stride approach speed (m/s) missing, before the rules | 289 | 0.000 |  |  |  |
| g | all four workshops: matched (app speed present) | rows with peak run-up speed (m/s) missing, before the rules | 289 | 0.000 |  |  |  |
| g | all four workshops: matched (app speed present) | rows with front-knee angle at foot contact (degrees) missing, before the rules | 289 | 0.000 |  |  |  |
| g | all four workshops: matched (app speed present) | rows with arm peak rotation speed (deg/s) missing, before the rules | 289 | 0.000 |  |  |  |
| g | all four workshops: matched (app speed present) | rows with hip peak rotation speed (deg/s) missing, before the rules | 289 | 0.000 |  |  |  |
| g | all four workshops: matched (app speed present) | rows with share with hip before arm missing, before the rules | 289 | 0.000 |  |  |  |
| g | all four workshops: unmatched (no app speed) | suit rows before the two rules | 174 | 174.000 |  |  |  |
| g | all four workshops: unmatched (no app speed) | removed by the approach-speed rule (run-up or stride speed outside 3 to 9 m/s) | 174 | 8.000 |  |  |  |
| g | all four workshops: unmatched (no app speed) | removed by the flight-time rule (largest run-up flight time above 1000 ms), applied after the approach-speed rule | 166 | 2.000 |  |  |  |
| g | all four workshops: unmatched (no app speed) | rows kept after the two rules | 174 | 164.000 |  |  |  |
| g | all four workshops: unmatched (no app speed) | rows with jump-stride approach speed (m/s) missing, before the rules | 174 | 0.000 |  |  |  |
| g | all four workshops: unmatched (no app speed) | rows with peak run-up speed (m/s) missing, before the rules | 174 | 0.000 |  |  |  |
| g | all four workshops: unmatched (no app speed) | rows with front-knee angle at foot contact (degrees) missing, before the rules | 174 | 0.000 |  |  |  |
| g | all four workshops: unmatched (no app speed) | rows with arm peak rotation speed (deg/s) missing, before the rules | 174 | 0.000 |  |  |  |
| g | all four workshops: unmatched (no app speed) | rows with hip peak rotation speed (deg/s) missing, before the rules | 174 | 0.000 |  |  |  |
| g | all four workshops: unmatched (no app speed) | rows with share with hip before arm missing, before the rules | 174 | 0.000 |  |  |  |
| g | all four workshops: matched | jump-stride approach speed (m/s): median and interquartile range | 280 | 5.415 | 5.057 | 5.842 |  |
| g | all four workshops: unmatched | jump-stride approach speed (m/s): median and interquartile range | 164 | 5.500 | 5.268 | 5.790 |  |
| g | all four workshops: matched minus unmatched | jump-stride approach speed (m/s): difference in medians | 444 | -0.085 | -0.310 | 0.115 | 0.108 |
| g | all four workshops: matched | peak run-up speed (m/s): median and interquartile range | 280 | 5.535 | 5.230 | 5.930 |  |
| g | all four workshops: unmatched | peak run-up speed (m/s): median and interquartile range | 164 | 5.675 | 5.357 | 5.893 |  |
| g | all four workshops: matched minus unmatched | peak run-up speed (m/s): difference in medians | 444 | -0.140 | -0.310 | 0.095 | 0.077 |
| g | all four workshops: matched | front-knee angle at foot contact (degrees): median and interquartile range | 280 | 20.000 | 10.000 | 32.000 |  |
| g | all four workshops: unmatched | front-knee angle at foot contact (degrees): median and interquartile range | 164 | 19.000 | 10.000 | 25.000 |  |
| g | all four workshops: matched minus unmatched | front-knee angle at foot contact (degrees): difference in medians | 444 | 1.000 | -3.000 | 7.000 | 0.085 |
| g | all four workshops: matched | arm peak rotation speed (deg/s): median and interquartile range | 280 | 2224.000 | 1605.000 | 2798.000 |  |
| g | all four workshops: unmatched | arm peak rotation speed (deg/s): median and interquartile range | 164 | 1880.000 | 1621.000 | 2668.500 |  |
| g | all four workshops: matched minus unmatched | arm peak rotation speed (deg/s): difference in medians | 444 | 344.000 | -371.000 | 728.025 | 0.136 |
| g | all four workshops: matched | hip peak rotation speed (deg/s): median and interquartile range | 280 | 756.500 | 640.750 | 914.250 |  |
| g | all four workshops: unmatched | hip peak rotation speed (deg/s): median and interquartile range | 164 | 759.000 | 643.750 | 935.250 |  |
| g | all four workshops: matched minus unmatched | hip peak rotation speed (deg/s): difference in medians | 444 | -2.500 | -83.525 | 97.050 | 0.784 |
| g | all four workshops: matched | share with hip before arm: share | 280 | 0.625 | 0.000 | 1.000 |  |
| g | all four workshops: unmatched | share with hip before arm: share | 164 | 0.463 | 0.000 | 1.000 |  |
| g | all four workshops: matched minus unmatched | share with hip before arm: difference in shares | 444 | 0.162 | -0.011 | 0.322 | 0.001 |
| g | Bengaluru (BLR001): matched (app speed present) | suit rows before the two rules | 145 | 145.000 |  |  |  |
| g | Bengaluru (BLR001): matched (app speed present) | removed by the approach-speed rule (run-up or stride speed outside 3 to 9 m/s) | 145 | 2.000 |  |  |  |
| g | Bengaluru (BLR001): matched (app speed present) | removed by the flight-time rule (largest run-up flight time above 1000 ms), applied after the approach-speed rule | 143 | 1.000 |  |  |  |
| g | Bengaluru (BLR001): matched (app speed present) | rows kept after the two rules | 145 | 142.000 |  |  |  |
| g | Bengaluru (BLR001): unmatched (no app speed) | suit rows before the two rules | 80 | 80.000 |  |  |  |
| g | Bengaluru (BLR001): unmatched (no app speed) | removed by the approach-speed rule (run-up or stride speed outside 3 to 9 m/s) | 80 | 8.000 |  |  |  |
| g | Bengaluru (BLR001): unmatched (no app speed) | removed by the flight-time rule (largest run-up flight time above 1000 ms), applied after the approach-speed rule | 72 | 0.000 |  |  |  |
| g | Bengaluru (BLR001): unmatched (no app speed) | rows kept after the two rules | 80 | 72.000 |  |  |  |
| g | Bengaluru (BLR001): matched | jump-stride approach speed (m/s): median and interquartile range | 142 | 5.440 | 5.082 | 5.897 |  |
| g | Bengaluru (BLR001): unmatched | jump-stride approach speed (m/s): median and interquartile range | 72 | 5.425 | 5.092 | 5.650 |  |
| g | Bengaluru (BLR001): matched minus unmatched | jump-stride approach speed (m/s): difference in medians | 214 | 0.015 | -0.190 | 0.420 | 0.075 |
| g | Bengaluru (BLR001): matched | peak run-up speed (m/s): median and interquartile range | 142 | 5.605 | 5.183 | 6.015 |  |
| g | Bengaluru (BLR001): unmatched | peak run-up speed (m/s): median and interquartile range | 72 | 5.690 | 5.315 | 5.873 |  |
| g | Bengaluru (BLR001): matched minus unmatched | peak run-up speed (m/s): difference in medians | 214 | -0.085 | -0.410 | 0.290 | 0.928 |
| g | Bengaluru (BLR001): matched | front-knee angle at foot contact (degrees): median and interquartile range | 142 | 19.500 | 10.250 | 33.000 |  |
| g | Bengaluru (BLR001): unmatched | front-knee angle at foot contact (degrees): median and interquartile range | 72 | 17.000 | 10.750 | 24.250 |  |
| g | Bengaluru (BLR001): matched minus unmatched | front-knee angle at foot contact (degrees): difference in medians | 214 | 2.500 | -5.000 | 11.000 | 0.238 |
| g | Bengaluru (BLR001): matched | arm peak rotation speed (deg/s): median and interquartile range | 142 | 2679.000 | 2213.000 | 2956.750 |  |
| g | Bengaluru (BLR001): unmatched | arm peak rotation speed (deg/s): median and interquartile range | 72 | 2609.500 | 2278.750 | 2798.000 |  |
| g | Bengaluru (BLR001): matched minus unmatched | arm peak rotation speed (deg/s): difference in medians | 214 | 69.500 | -198.662 | 377.087 | 0.162 |
| g | Bengaluru (BLR001): matched | hip peak rotation speed (deg/s): median and interquartile range | 142 | 772.500 | 659.250 | 945.750 |  |
| g | Bengaluru (BLR001): unmatched | hip peak rotation speed (deg/s): median and interquartile range | 72 | 763.000 | 654.000 | 950.000 |  |
| g | Bengaluru (BLR001): matched minus unmatched | hip peak rotation speed (deg/s): difference in medians | 214 | 9.500 | -166.025 | 140.025 | 0.701 |
| g | Bengaluru (BLR001): matched | share with hip before arm: share | 142 | 0.620 | 0.000 | 1.000 |  |
| g | Bengaluru (BLR001): unmatched | share with hip before arm: share | 72 | 0.361 | 0.000 | 1.000 |  |
| g | Bengaluru (BLR001): matched minus unmatched | share with hip before arm: difference in shares | 214 | 0.259 | 0.018 | 0.493 | below 0.001 |
| g | Delhi (DEL002): matched (app speed present) | suit rows before the two rules | 30 | 30.000 |  |  |  |
| g | Delhi (DEL002): matched (app speed present) | removed by the approach-speed rule (run-up or stride speed outside 3 to 9 m/s) | 30 | 0.000 |  |  |  |
| g | Delhi (DEL002): matched (app speed present) | removed by the flight-time rule (largest run-up flight time above 1000 ms), applied after the approach-speed rule | 30 | 0.000 |  |  |  |
| g | Delhi (DEL002): matched (app speed present) | rows kept after the two rules | 30 | 30.000 |  |  |  |
| g | Delhi (DEL002): unmatched (no app speed) | suit rows before the two rules | 35 | 35.000 |  |  |  |
| g | Delhi (DEL002): unmatched (no app speed) | removed by the approach-speed rule (run-up or stride speed outside 3 to 9 m/s) | 35 | 0.000 |  |  |  |
| g | Delhi (DEL002): unmatched (no app speed) | removed by the flight-time rule (largest run-up flight time above 1000 ms), applied after the approach-speed rule | 35 | 0.000 |  |  |  |
| g | Delhi (DEL002): unmatched (no app speed) | rows kept after the two rules | 35 | 35.000 |  |  |  |
| g | Delhi (DEL002): matched | jump-stride approach speed (m/s): median and interquartile range | 30 | 5.505 | 5.298 | 5.638 |  |
| g | Delhi (DEL002): unmatched | jump-stride approach speed (m/s): median and interquartile range | 35 | 5.510 | 5.355 | 5.710 |  |
| g | Delhi (DEL002): matched minus unmatched | jump-stride approach speed (m/s): difference in medians | 65 | -0.005 | -0.105 | 0.090 | 0.506 |
| g | Delhi (DEL002): matched | peak run-up speed (m/s): median and interquartile range | 30 | 5.450 | 5.300 | 5.640 |  |
| g | Delhi (DEL002): unmatched | peak run-up speed (m/s): median and interquartile range | 35 | 5.420 | 5.295 | 5.605 |  |
| g | Delhi (DEL002): matched minus unmatched | peak run-up speed (m/s): difference in medians | 65 | 0.030 | -0.140 | 0.160 | 0.473 |
| g | Delhi (DEL002): matched | front-knee angle at foot contact (degrees): median and interquartile range | 30 | 17.000 | 7.250 | 25.000 |  |
| g | Delhi (DEL002): unmatched | front-knee angle at foot contact (degrees): median and interquartile range | 35 | 14.000 | 6.000 | 23.500 |  |
| g | Delhi (DEL002): matched minus unmatched | front-knee angle at foot contact (degrees): difference in medians | 65 | 3.000 | -9.500 | 13.000 | 0.612 |
| g | Delhi (DEL002): matched | arm peak rotation speed (deg/s): median and interquartile range | 30 | 1653.500 | 1547.250 | 1704.500 |  |
| g | Delhi (DEL002): unmatched | arm peak rotation speed (deg/s): median and interquartile range | 35 | 1678.000 | 1261.000 | 1758.500 |  |
| g | Delhi (DEL002): matched minus unmatched | arm peak rotation speed (deg/s): difference in medians | 65 | -24.500 | -172.762 | 334.025 | 0.622 |
| g | Delhi (DEL002): matched | hip peak rotation speed (deg/s): median and interquartile range | 30 | 639.000 | 569.250 | 883.500 |  |
| g | Delhi (DEL002): unmatched | hip peak rotation speed (deg/s): median and interquartile range | 35 | 815.000 | 603.000 | 1054.000 |  |
| g | Delhi (DEL002): matched minus unmatched | hip peak rotation speed (deg/s): difference in medians | 65 | -176.000 | -357.000 | 67.000 | 0.114 |
| g | Delhi (DEL002): matched | share with hip before arm: share | 30 | 0.567 | 0.000 | 1.000 |  |
| g | Delhi (DEL002): unmatched | share with hip before arm: share | 35 | 0.600 | 0.000 | 1.000 |  |
| g | Delhi (DEL002): matched minus unmatched | share with hip before arm: difference in shares | 65 | -0.033 | -0.350 | 0.279 | 0.793 |
| g | Ludhiana (LDH001): matched (app speed present) | suit rows before the two rules | 64 | 64.000 |  |  |  |
| g | Ludhiana (LDH001): matched (app speed present) | removed by the approach-speed rule (run-up or stride speed outside 3 to 9 m/s) | 64 | 0.000 |  |  |  |
| g | Ludhiana (LDH001): matched (app speed present) | removed by the flight-time rule (largest run-up flight time above 1000 ms), applied after the approach-speed rule | 64 | 4.000 |  |  |  |
| g | Ludhiana (LDH001): matched (app speed present) | rows kept after the two rules | 64 | 60.000 |  |  |  |
| g | Ludhiana (LDH001): unmatched (no app speed) | suit rows before the two rules | 20 | 20.000 |  |  |  |
| g | Ludhiana (LDH001): unmatched (no app speed) | removed by the approach-speed rule (run-up or stride speed outside 3 to 9 m/s) | 20 | 0.000 |  |  |  |
| g | Ludhiana (LDH001): unmatched (no app speed) | removed by the flight-time rule (largest run-up flight time above 1000 ms), applied after the approach-speed rule | 20 | 2.000 |  |  |  |
| g | Ludhiana (LDH001): unmatched (no app speed) | rows kept after the two rules | 20 | 18.000 |  |  |  |
| g | Ludhiana (LDH001): matched | jump-stride approach speed (m/s): median and interquartile range | 60 | 5.145 | 4.797 | 5.443 |  |
| g | Ludhiana (LDH001): unmatched | jump-stride approach speed (m/s): median and interquartile range | 18 | 5.390 | 5.098 | 5.600 |  |
| g | Ludhiana (LDH001): matched minus unmatched | jump-stride approach speed (m/s): difference in medians | 78 | -0.245 | -0.630 | 0.050 | 0.068 |
| g | Ludhiana (LDH001): matched | peak run-up speed (m/s): median and interquartile range | 60 | 5.415 | 5.207 | 5.760 |  |
| g | Ludhiana (LDH001): unmatched | peak run-up speed (m/s): median and interquartile range | 18 | 5.690 | 5.433 | 5.965 |  |
| g | Ludhiana (LDH001): matched minus unmatched | peak run-up speed (m/s): difference in medians | 78 | -0.275 | -0.600 | -0.015 | 0.033 |
| g | Ludhiana (LDH001): matched | front-knee angle at foot contact (degrees): median and interquartile range | 60 | 21.000 | 11.500 | 32.500 |  |
| g | Ludhiana (LDH001): unmatched | front-knee angle at foot contact (degrees): median and interquartile range | 18 | 22.500 | 16.750 | 32.000 |  |
| g | Ludhiana (LDH001): matched minus unmatched | front-knee angle at foot contact (degrees): difference in medians | 78 | -1.500 | -12.000 | 8.000 | 0.686 |
| g | Ludhiana (LDH001): matched | arm peak rotation speed (deg/s): median and interquartile range | 60 | 2451.000 | 2010.500 | 2804.750 |  |
| g | Ludhiana (LDH001): unmatched | arm peak rotation speed (deg/s): median and interquartile range | 18 | 2937.000 | 2525.250 | 3025.250 |  |
| g | Ludhiana (LDH001): matched minus unmatched | arm peak rotation speed (deg/s): difference in medians | 78 | -486.000 | -963.237 | -27.875 | 0.001 |
| g | Ludhiana (LDH001): matched | hip peak rotation speed (deg/s): median and interquartile range | 60 | 829.000 | 730.250 | 923.500 |  |
| g | Ludhiana (LDH001): unmatched | hip peak rotation speed (deg/s): median and interquartile range | 18 | 833.000 | 755.250 | 954.000 |  |
| g | Ludhiana (LDH001): matched minus unmatched | hip peak rotation speed (deg/s): difference in medians | 78 | -4.000 | -122.013 | 67.000 | 0.499 |
| g | Ludhiana (LDH001): matched | share with hip before arm: share | 60 | 0.583 | 0.000 | 1.000 |  |
| g | Ludhiana (LDH001): unmatched | share with hip before arm: share | 18 | 0.778 | 1.000 | 1.000 |  |
| g | Ludhiana (LDH001): matched minus unmatched | share with hip before arm: difference in shares | 78 | -0.194 | -0.417 | 0.044 | 0.139 |
| g | Raipur (RAI001): matched (app speed present) | suit rows before the two rules | 50 | 50.000 |  |  |  |
| g | Raipur (RAI001): matched (app speed present) | removed by the approach-speed rule (run-up or stride speed outside 3 to 9 m/s) | 50 | 0.000 |  |  |  |
| g | Raipur (RAI001): matched (app speed present) | removed by the flight-time rule (largest run-up flight time above 1000 ms), applied after the approach-speed rule | 50 | 2.000 |  |  |  |
| g | Raipur (RAI001): matched (app speed present) | rows kept after the two rules | 50 | 48.000 |  |  |  |
| g | Raipur (RAI001): unmatched (no app speed) | suit rows before the two rules | 39 | 39.000 |  |  |  |
| g | Raipur (RAI001): unmatched (no app speed) | removed by the approach-speed rule (run-up or stride speed outside 3 to 9 m/s) | 39 | 0.000 |  |  |  |
| g | Raipur (RAI001): unmatched (no app speed) | removed by the flight-time rule (largest run-up flight time above 1000 ms), applied after the approach-speed rule | 39 | 0.000 |  |  |  |
| g | Raipur (RAI001): unmatched (no app speed) | rows kept after the two rules | 39 | 39.000 |  |  |  |
| g | Raipur (RAI001): matched | jump-stride approach speed (m/s): median and interquartile range | 48 | 5.805 | 5.168 | 5.973 |  |
| g | Raipur (RAI001): unmatched | jump-stride approach speed (m/s): median and interquartile range | 39 | 5.970 | 5.660 | 6.180 |  |
| g | Raipur (RAI001): matched minus unmatched | jump-stride approach speed (m/s): difference in medians | 87 | -0.165 | -0.810 | 0.220 | 0.014 |
| g | Raipur (RAI001): matched | peak run-up speed (m/s): median and interquartile range | 48 | 5.790 | 5.275 | 6.012 |  |
| g | Raipur (RAI001): unmatched | peak run-up speed (m/s): median and interquartile range | 39 | 5.860 | 5.635 | 6.340 |  |
| g | Raipur (RAI001): matched minus unmatched | peak run-up speed (m/s): difference in medians | 87 | -0.070 | -0.880 | 0.260 | 0.023 |
| g | Raipur (RAI001): matched | front-knee angle at foot contact (degrees): median and interquartile range | 48 | 20.000 | 10.750 | 30.250 |  |
| g | Raipur (RAI001): unmatched | front-knee angle at foot contact (degrees): median and interquartile range | 39 | 21.000 | 10.000 | 25.500 |  |
| g | Raipur (RAI001): matched minus unmatched | front-knee angle at foot contact (degrees): difference in medians | 87 | -1.000 | -11.500 | 9.000 | 0.522 |
| g | Raipur (RAI001): matched | arm peak rotation speed (deg/s): median and interquartile range | 48 | 1376.500 | 1214.000 | 1601.750 |  |
| g | Raipur (RAI001): unmatched | arm peak rotation speed (deg/s): median and interquartile range | 39 | 1596.000 | 1435.000 | 1691.500 |  |
| g | Raipur (RAI001): matched minus unmatched | arm peak rotation speed (deg/s): difference in medians | 87 | -219.500 | -342.000 | -10.000 | 0.004 |
| g | Raipur (RAI001): matched | hip peak rotation speed (deg/s): median and interquartile range | 48 | 673.500 | 619.250 | 814.000 |  |
| g | Raipur (RAI001): unmatched | hip peak rotation speed (deg/s): median and interquartile range | 39 | 670.000 | 596.500 | 767.500 |  |
| g | Raipur (RAI001): matched minus unmatched | hip peak rotation speed (deg/s): difference in medians | 87 | 3.500 | -102.500 | 177.512 | 0.525 |
| g | Raipur (RAI001): matched | share with hip before arm: share | 48 | 0.729 | 0.000 | 1.000 |  |
| g | Raipur (RAI001): unmatched | share with hip before arm: share | 39 | 0.385 | 0.000 | 1.000 |  |
| g | Raipur (RAI001): matched minus unmatched | share with hip before arm: difference in shares | 87 | 0.345 | -0.069 | 0.644 | 0.001 |
| g | all four workshops: matched | check: matched rows kept equal the analysis balls (same capture and ball index) | 280 | 1.000 |  |  |  |
| h | all four workshops | minimum of the field | 280 | 1.000 |  |  |  |
| h | all four workshops | maximum of the field | 280 | 14.000 |  |  |  |
| h | all four workshops | balls at the value 14 | 280 | 191.000 |  |  |  |
| h | all four workshops | balls at the value 13 | 280 | 5.000 |  |  |  |
| h | all four workshops | balls at the value 12 | 280 | 12.000 |  |  |  |
| h | all four workshops | balls at the value 11 | 280 | 8.000 |  |  |  |
| h | all four workshops | balls at the value 10 | 280 | 10.000 |  |  |  |
| h | all four workshops | balls at the value 9 | 280 | 11.000 |  |  |  |
| h | all four workshops | balls at the value 8 | 280 | 5.000 |  |  |  |
| h | all four workshops | balls at the value 7 | 280 | 7.000 |  |  |  |
| h | all four workshops | balls at the value 6 | 280 | 5.000 |  |  |  |
| h | all four workshops | balls at the value 5 | 280 | 8.000 |  |  |  |
| h | all four workshops | balls at the value 4 | 280 | 6.000 |  |  |  |
| h | all four workshops | balls at the value 3 | 280 | 4.000 |  |  |  |
| h | all four workshops | balls at the value 2 | 280 | 5.000 |  |  |  |
| h | all four workshops | balls at the value 1 | 280 | 3.000 |  |  |  |
| h | all four workshops | distinct values | 280 | 14.000 |  |  |  |
| h | Bengaluru (BLR001) | minimum of the field | 142 | 1.000 |  |  |  |
| h | Bengaluru (BLR001) | maximum of the field | 142 | 14.000 |  |  |  |
| h | Bengaluru (BLR001) | balls at the value 14 | 142 | 93.000 |  |  |  |
| h | Bengaluru (BLR001) | balls at the value 13 | 142 | 3.000 |  |  |  |
| h | Bengaluru (BLR001) | balls at the value 12 | 142 | 9.000 |  |  |  |
| h | Bengaluru (BLR001) | balls at the value 11 | 142 | 4.000 |  |  |  |
| h | Bengaluru (BLR001) | balls at the value 10 | 142 | 6.000 |  |  |  |
| h | Bengaluru (BLR001) | balls at the value 9 | 142 | 7.000 |  |  |  |
| h | Bengaluru (BLR001) | balls at the value 8 | 142 | 2.000 |  |  |  |
| h | Bengaluru (BLR001) | balls at the value 7 | 142 | 4.000 |  |  |  |
| h | Bengaluru (BLR001) | balls at the value 6 | 142 | 2.000 |  |  |  |
| h | Bengaluru (BLR001) | balls at the value 5 | 142 | 4.000 |  |  |  |
| h | Bengaluru (BLR001) | balls at the value 4 | 142 | 2.000 |  |  |  |
| h | Bengaluru (BLR001) | balls at the value 3 | 142 | 2.000 |  |  |  |
| h | Bengaluru (BLR001) | balls at the value 2 | 142 | 2.000 |  |  |  |
| h | Bengaluru (BLR001) | balls at the value 1 | 142 | 2.000 |  |  |  |
| h | Bengaluru (BLR001) | distinct values | 142 | 14.000 |  |  |  |
| h | Delhi (DEL002) | minimum of the field | 30 | 2.000 |  |  |  |
| h | Delhi (DEL002) | maximum of the field | 30 | 14.000 |  |  |  |
| h | Delhi (DEL002) | balls at the value 14 | 30 | 23.000 |  |  |  |
| h | Delhi (DEL002) | balls at the value 13 | 30 | 1.000 |  |  |  |
| h | Delhi (DEL002) | balls at the value 12 | 30 | 1.000 |  |  |  |
| h | Delhi (DEL002) | balls at the value 7 | 30 | 2.000 |  |  |  |
| h | Delhi (DEL002) | balls at the value 6 | 30 | 1.000 |  |  |  |
| h | Delhi (DEL002) | balls at the value 5 | 30 | 1.000 |  |  |  |
| h | Delhi (DEL002) | balls at the value 2 | 30 | 1.000 |  |  |  |
| h | Delhi (DEL002) | distinct values | 30 | 7.000 |  |  |  |
| h | Ludhiana (LDH001) | minimum of the field | 60 | 1.000 |  |  |  |
| h | Ludhiana (LDH001) | maximum of the field | 60 | 14.000 |  |  |  |
| h | Ludhiana (LDH001) | balls at the value 14 | 60 | 40.000 |  |  |  |
| h | Ludhiana (LDH001) | balls at the value 12 | 60 | 2.000 |  |  |  |
| h | Ludhiana (LDH001) | balls at the value 11 | 60 | 2.000 |  |  |  |
| h | Ludhiana (LDH001) | balls at the value 10 | 60 | 2.000 |  |  |  |
| h | Ludhiana (LDH001) | balls at the value 9 | 60 | 3.000 |  |  |  |
| h | Ludhiana (LDH001) | balls at the value 8 | 60 | 2.000 |  |  |  |
| h | Ludhiana (LDH001) | balls at the value 7 | 60 | 1.000 |  |  |  |
| h | Ludhiana (LDH001) | balls at the value 5 | 60 | 1.000 |  |  |  |
| h | Ludhiana (LDH001) | balls at the value 4 | 60 | 2.000 |  |  |  |
| h | Ludhiana (LDH001) | balls at the value 3 | 60 | 2.000 |  |  |  |
| h | Ludhiana (LDH001) | balls at the value 2 | 60 | 2.000 |  |  |  |
| h | Ludhiana (LDH001) | balls at the value 1 | 60 | 1.000 |  |  |  |
| h | Ludhiana (LDH001) | distinct values | 60 | 12.000 |  |  |  |
| h | Raipur (RAI001) | minimum of the field | 48 | 4.000 |  |  |  |
| h | Raipur (RAI001) | maximum of the field | 48 | 14.000 |  |  |  |
| h | Raipur (RAI001) | balls at the value 14 | 48 | 35.000 |  |  |  |
| h | Raipur (RAI001) | balls at the value 13 | 48 | 1.000 |  |  |  |
| h | Raipur (RAI001) | balls at the value 11 | 48 | 2.000 |  |  |  |
| h | Raipur (RAI001) | balls at the value 10 | 48 | 2.000 |  |  |  |
| h | Raipur (RAI001) | balls at the value 9 | 48 | 1.000 |  |  |  |
| h | Raipur (RAI001) | balls at the value 8 | 48 | 1.000 |  |  |  |
| h | Raipur (RAI001) | balls at the value 6 | 48 | 2.000 |  |  |  |
| h | Raipur (RAI001) | balls at the value 5 | 48 | 2.000 |  |  |  |
| h | Raipur (RAI001) | balls at the value 4 | 48 | 2.000 |  |  |  |
| h | Raipur (RAI001) | distinct values | 48 | 9.000 |  |  |  |
| h | all suit rows, four workshops | balls at the field maximum (14) | 463 | 306.000 |  |  |  |
| i | Ferdinands, Kersting and Marshall 2013, skilled bowlers; printed spread read as SD (primary reading) | pelvis before thorax, correlation between timings 0: expected share (%) |  | 99.9997 |  |  |  |
| i | Ferdinands, Kersting and Marshall 2013, skilled bowlers; printed spread read as SD (primary reading) | pelvis before thorax, correlation between timings 0.3: expected share (%) |  | 100.0000 |  |  |  |
| i | Ferdinands, Kersting and Marshall 2013, skilled bowlers; printed spread read as SD (primary reading) | pelvis before thorax, correlation between timings 0.5: expected share (%) |  | 100.0000 |  |  |  |
| i | Ferdinands, Kersting and Marshall 2013, skilled bowlers; printed spread read as SD (primary reading) | pelvis before thorax, correlation between timings 0.7: expected share (%) |  | 100.0000 |  |  |  |
| i | Ferdinands, Kersting and Marshall 2013, skilled bowlers; printed spread read as SD (primary reading) | pelvis before upper arm, correlation between timings 0: expected share (%) |  | 100.0000 |  |  |  |
| i | Ferdinands, Kersting and Marshall 2013, skilled bowlers; printed spread read as SD (primary reading) | pelvis before upper arm, correlation between timings 0.3: expected share (%) |  | 100.0000 |  |  |  |
| i | Ferdinands, Kersting and Marshall 2013, skilled bowlers; printed spread read as SD (primary reading) | pelvis before upper arm, correlation between timings 0.5: expected share (%) |  | 100.0000 |  |  |  |
| i | Ferdinands, Kersting and Marshall 2013, skilled bowlers; printed spread read as SD (primary reading) | pelvis before upper arm, correlation between timings 0.7: expected share (%) |  | 100.0000 |  |  |  |
| i | Ferdinands, Kersting and Marshall 2013, skilled bowlers; printed spread read as SE with n = 34 (SD = value x sqrt(34)) | pelvis before thorax, correlation between timings 0: expected share (%) |  | 78.1264 |  |  |  |
| i | Ferdinands, Kersting and Marshall 2013, skilled bowlers; printed spread read as SE with n = 34 (SD = value x sqrt(34)) | pelvis before thorax, correlation between timings 0.3: expected share (%) |  | 81.7403 |  |  |  |
| i | Ferdinands, Kersting and Marshall 2013, skilled bowlers; printed spread read as SE with n = 34 (SD = value x sqrt(34)) | pelvis before thorax, correlation between timings 0.5: expected share (%) |  | 85.0526 |  |  |  |
| i | Ferdinands, Kersting and Marshall 2013, skilled bowlers; printed spread read as SE with n = 34 (SD = value x sqrt(34)) | pelvis before thorax, correlation between timings 0.7: expected share (%) |  | 89.5391 |  |  |  |
| i | Ferdinands, Kersting and Marshall 2013, skilled bowlers; printed spread read as SE with n = 34 (SD = value x sqrt(34)) | pelvis before upper arm, correlation between timings 0: expected share (%) |  | 99.9182 |  |  |  |
| i | Ferdinands, Kersting and Marshall 2013, skilled bowlers; printed spread read as SE with n = 34 (SD = value x sqrt(34)) | pelvis before upper arm, correlation between timings 0.3: expected share (%) |  | 99.9917 |  |  |  |
| i | Ferdinands, Kersting and Marshall 2013, skilled bowlers; printed spread read as SE with n = 34 (SD = value x sqrt(34)) | pelvis before upper arm, correlation between timings 0.5: expected share (%) |  | 99.9996 |  |  |  |
| i | Ferdinands, Kersting and Marshall 2013, skilled bowlers; printed spread read as SE with n = 34 (SD = value x sqrt(34)) | pelvis before upper arm, correlation between timings 0.7: expected share (%) |  | 100.0000 |  |  |  |
| i | Ferdinands, Kersting and Marshall 2013, skilled bowlers; printed spread read as 95% half-width with n = 34 (SD = value x sqrt(34) / t, t = 2.035) | pelvis before thorax, correlation between timings 0: expected share (%) |  | 94.2917 |  |  |  |
| i | Ferdinands, Kersting and Marshall 2013, skilled bowlers; printed spread read as 95% half-width with n = 34 (SD = value x sqrt(34) / t, t = 2.035) | pelvis before thorax, correlation between timings 0.3: expected share (%) |  | 96.7283 |  |  |  |
| i | Ferdinands, Kersting and Marshall 2013, skilled bowlers; printed spread read as 95% half-width with n = 34 (SD = value x sqrt(34) / t, t = 2.035) | pelvis before thorax, correlation between timings 0.5: expected share (%) |  | 98.2710 |  |  |  |
| i | Ferdinands, Kersting and Marshall 2013, skilled bowlers; printed spread read as 95% half-width with n = 34 (SD = value x sqrt(34) / t, t = 2.035) | pelvis before thorax, correlation between timings 0.7: expected share (%) |  | 99.4687 |  |  |  |
| i | Ferdinands, Kersting and Marshall 2013, skilled bowlers; printed spread read as 95% half-width with n = 34 (SD = value x sqrt(34) / t, t = 2.035) | pelvis before upper arm, correlation between timings 0: expected share (%) |  | 100.0000 |  |  |  |
| i | Ferdinands, Kersting and Marshall 2013, skilled bowlers; printed spread read as 95% half-width with n = 34 (SD = value x sqrt(34) / t, t = 2.035) | pelvis before upper arm, correlation between timings 0.3: expected share (%) |  | 100.0000 |  |  |  |
| i | Ferdinands, Kersting and Marshall 2013, skilled bowlers; printed spread read as 95% half-width with n = 34 (SD = value x sqrt(34) / t, t = 2.035) | pelvis before upper arm, correlation between timings 0.5: expected share (%) |  | 100.0000 |  |  |  |
| i | Ferdinands, Kersting and Marshall 2013, skilled bowlers; printed spread read as 95% half-width with n = 34 (SD = value x sqrt(34) / t, t = 2.035) | pelvis before upper arm, correlation between timings 0.7: expected share (%) |  | 100.0000 |  |  |  |
| i | Middleton 2011 thesis, amateur bowlers; between bowlers, SD as printed (Table 5.4) | pelvis before thorax, correlation between timings 0: expected share (%) |  | 69.9659 |  |  |  |
| i | Middleton 2011 thesis, amateur bowlers; between bowlers, SD as printed (Table 5.4) | pelvis before thorax, correlation between timings 0.3: expected share (%) |  | 73.1578 |  |  |  |
| i | Middleton 2011 thesis, amateur bowlers; between bowlers, SD as printed (Table 5.4) | pelvis before thorax, correlation between timings 0.5: expected share (%) |  | 76.3821 |  |  |  |
| i | Middleton 2011 thesis, amateur bowlers; between bowlers, SD as printed (Table 5.4) | pelvis before thorax, correlation between timings 0.7: expected share (%) |  | 81.4380 |  |  |  |
| i | Middleton 2011 thesis, amateur bowlers; per ball, within-bowler SD added in quadrature (Table 7.4) | pelvis before thorax, correlation between timings 0: expected share (%) |  | 68.2304 |  |  |  |
| i | Middleton 2011 thesis, amateur bowlers; per ball, within-bowler SD added in quadrature (Table 7.4) | pelvis before thorax, correlation between timings 0.3: expected share (%) |  | 71.1947 |  |  |  |
| i | Middleton 2011 thesis, amateur bowlers; per ball, within-bowler SD added in quadrature (Table 7.4) | pelvis before thorax, correlation between timings 0.5: expected share (%) |  | 74.2159 |  |  |  |
| i | Middleton 2011 thesis, amateur bowlers; per ball, within-bowler SD added in quadrature (Table 7.4) | pelvis before thorax, correlation between timings 0.7: expected share (%) |  | 79.0263 |  |  |  |
| i | Middleton 2011 thesis, high-performance bowlers; between bowlers, SD as printed (Table 5.4) | pelvis before thorax, correlation between timings 0: expected share (%) |  | 69.7072 |  |  |  |
| i | Middleton 2011 thesis, high-performance bowlers; between bowlers, SD as printed (Table 5.4) | pelvis before thorax, correlation between timings 0.3: expected share (%) |  | 73.1295 |  |  |  |
| i | Middleton 2011 thesis, high-performance bowlers; between bowlers, SD as printed (Table 5.4) | pelvis before thorax, correlation between timings 0.5: expected share (%) |  | 76.7222 |  |  |  |
| i | Middleton 2011 thesis, high-performance bowlers; between bowlers, SD as printed (Table 5.4) | pelvis before thorax, correlation between timings 0.7: expected share (%) |  | 82.6923 |  |  |  |
| i | Middleton 2011 thesis, high-performance bowlers; per ball, within-bowler SD added in quadrature (Table 7.4) | pelvis before thorax, correlation between timings 0: expected share (%) |  | 65.2683 |  |  |  |
| i | Middleton 2011 thesis, high-performance bowlers; per ball, within-bowler SD added in quadrature (Table 7.4) | pelvis before thorax, correlation between timings 0.3: expected share (%) |  | 68.0533 |  |  |  |
| i | Middleton 2011 thesis, high-performance bowlers; per ball, within-bowler SD added in quadrature (Table 7.4) | pelvis before thorax, correlation between timings 0.5: expected share (%) |  | 71.0591 |  |  |  |
| i | Middleton 2011 thesis, high-performance bowlers; per ball, within-bowler SD added in quadrature (Table 7.4) | pelvis before thorax, correlation between timings 0.7: expected share (%) |  | 76.3166 |  |  |  |
| i | Middleton 2011 thesis, amateur bowlers; between bowlers, SD as printed (Table 5.4) | pelvis before shoulder internal rotation, correlation between timings 0: expected share (%) |  | 63.4270 |  |  |  |
| i | Middleton 2011 thesis, amateur bowlers; between bowlers, SD as printed (Table 5.4) | pelvis before shoulder internal rotation, correlation between timings 0.3: expected share (%) |  | 65.3001 |  |  |  |
| i | Middleton 2011 thesis, amateur bowlers; between bowlers, SD as printed (Table 5.4) | pelvis before shoulder internal rotation, correlation between timings 0.5: expected share (%) |  | 67.0943 |  |  |  |
| i | Middleton 2011 thesis, amateur bowlers; between bowlers, SD as printed (Table 5.4) | pelvis before shoulder internal rotation, correlation between timings 0.7: expected share (%) |  | 69.7138 |  |  |  |
| i | Middleton 2011 thesis, amateur bowlers; per ball, within-bowler SD added in quadrature (Table 7.4) | pelvis before shoulder internal rotation, correlation between timings 0: expected share (%) |  | 61.4774 |  |  |  |
| i | Middleton 2011 thesis, amateur bowlers; per ball, within-bowler SD added in quadrature (Table 7.4) | pelvis before shoulder internal rotation, correlation between timings 0.3: expected share (%) |  | 63.0112 |  |  |  |
| i | Middleton 2011 thesis, amateur bowlers; per ball, within-bowler SD added in quadrature (Table 7.4) | pelvis before shoulder internal rotation, correlation between timings 0.5: expected share (%) |  | 64.4575 |  |  |  |
| i | Middleton 2011 thesis, amateur bowlers; per ball, within-bowler SD added in quadrature (Table 7.4) | pelvis before shoulder internal rotation, correlation between timings 0.7: expected share (%) |  | 66.5251 |  |  |  |
| j | primary model M1 (block 0) | between-bowler slope of ball speed on approach speed (km/h per m/s) | 280 | 19.005 | 13.118 | 24.893 | below 0.001 |
| j | primary model M1 (block 0) | between-bowler slope of ball speed on approach speed (m/s of ball speed per m/s of approach speed; km/h divided by 3.6) | 280 | 5.279 | 3.644 | 6.915 | below 0.001 |
| j | primary model M1 (block 0) | within-bowler slope of ball speed on approach speed (km/h per m/s) | 280 | 1.277 | -0.733 | 3.287 | 0.213 |
| j | primary model M1 (block 0) | within-bowler slope of ball speed on approach speed (m/s of ball speed per m/s of approach speed; km/h divided by 3.6) | 280 | 0.355 | -0.204 | 0.913 | 0.213 |

Note. Scheme D (44 bowlers) wherever a bowler count applies; parts a, g, i and j do not depend on it. Parts d and f of the same block are in Table C1 of the paper. Lower and upper are 95% intervals where the measure is an estimate with an interval, and the 25th and 75th percentiles for the single-group summaries in part g; the file's notes column says which for each row. Parts a, c and h have no intervals. In part b, a comparison with fewer than 5 balls on one side shows the estimate only. Part i gives expected shares in percent for correlations of 0, 0.3, 0.5 and 0.7 between the two timings, as authors' estimates from published group means.

Source: 29_Outside_review_checks.csv, sections a, b, c, e, g, h, i and j, primary scheme. Estimates and bounds are rounded to three decimals (four in part i) and p values to three decimals. The notes column of the file gives the method for each row and is not repeated here.

## Table S12. Results by export version: what differs between the two versions of the suit's export (part a, on the 280 analysis balls and on all 463 suit rows from the four workshops), the paper's descriptive statements by version (b), the main results within each version (c), tests of whether the relations differ between versions (d), peak sizes with the arm reading put on one scale (e) and the front-knee term with readings at 2 degrees or below removed (f), primary bowler count

| Part | Group | Measure | n | Estimate | Lower | Upper | p |
|---|---|---|---|---|---|---|---|
| a | 280 analysis balls: earlier | number of balls | 78 | 78 |  |  |  |
| a | 280 analysis balls: earlier | share of balls with the leading-arm rotation speed field (MaxLeadingArmRotationSpeed) present | 78 | 0.000 |  |  |  |
| a | 280 analysis balls: earlier | share of balls with the front-thigh speed field (MaxFrontThighSpeed) present | 78 | 0.000 |  |  |  |
| a | 280 analysis balls: earlier | hip peak rotation speed, median (lo and hi are the 25th and 75th percentiles; deg/s) | 78 | 668.000 | 600.000 | 826.750 |  |
| a | 280 analysis balls: earlier | hip peak rotation speed, maximum (deg/s) | 78 | 1472.000 |  |  |  |
| a | 280 analysis balls: earlier | back peak rotation speed, median (lo and hi are the 25th and 75th percentiles; deg/s) | 78 | 858.000 | 662.500 | 1129.000 |  |
| a | 280 analysis balls: earlier | back peak rotation speed, maximum (deg/s) | 78 | 1762.000 |  |  |  |
| a | 280 analysis balls: earlier | shoulder peak rotation speed, median (lo and hi are the 25th and 75th percentiles; deg/s) | 78 | 814.000 | 587.000 | 1039.250 |  |
| a | 280 analysis balls: earlier | shoulder peak rotation speed, maximum (deg/s) | 78 | 1713.000 |  |  |  |
| a | 280 analysis balls: earlier | arm peak rotation speed, median (lo and hi are the 25th and 75th percentiles; deg/s) | 78 | 1539.000 | 1240.000 | 1679.500 |  |
| a | 280 analysis balls: earlier | arm peak rotation speed, maximum (deg/s) | 78 | 1822.000 |  |  |  |
| a | 280 analysis balls: earlier | share of balls on which the arm peak is the largest of the four (strictly) | 78 | 0.833 |  |  |  |
| a | 280 analysis balls: earlier | front-knee angle at front-foot contact, minimum (degrees) | 78 | 0.000 |  |  |  |
| a | 280 analysis balls: earlier | share of balls with front-knee angle at 2 degrees or below | 78 | 0.064 |  |  |  |
| a | 280 analysis balls: earlier | front-knee angle at front-foot contact, median (degrees) | 78 | 19.000 |  |  |  |
| a | 280 analysis balls: earlier | ball speed, median (km/h) | 78 | 106.000 |  |  |  |
| a | 280 analysis balls: earlier | jump-stride approach speed, median (m/s) | 78 | 5.600 |  |  |  |
| a | 280 analysis balls: later | number of balls | 202 | 202 |  |  |  |
| a | 280 analysis balls: later | share of balls with the leading-arm rotation speed field (MaxLeadingArmRotationSpeed) present | 202 | 1.000 |  |  |  |
| a | 280 analysis balls: later | share of balls with the front-thigh speed field (MaxFrontThighSpeed) present | 202 | 1.000 |  |  |  |
| a | 280 analysis balls: later | hip peak rotation speed, median (lo and hi are the 25th and 75th percentiles; deg/s) | 202 | 797.000 | 674.250 | 935.750 |  |
| a | 280 analysis balls: later | hip peak rotation speed, maximum (deg/s) | 202 | 1683.000 |  |  |  |
| a | 280 analysis balls: later | back peak rotation speed, median (lo and hi are the 25th and 75th percentiles; deg/s) | 202 | 768.000 | 603.500 | 935.250 |  |
| a | 280 analysis balls: later | back peak rotation speed, maximum (deg/s) | 202 | 1503.000 |  |  |  |
| a | 280 analysis balls: later | shoulder peak rotation speed, median (lo and hi are the 25th and 75th percentiles; deg/s) | 202 | 1152.500 | 1015.000 | 1396.500 |  |
| a | 280 analysis balls: later | shoulder peak rotation speed, maximum (deg/s) | 202 | 2121.000 |  |  |  |
| a | 280 analysis balls: later | arm peak rotation speed, median (lo and hi are the 25th and 75th percentiles; deg/s) | 202 | 2637.500 | 2127.750 | 2918.500 |  |
| a | 280 analysis balls: later | arm peak rotation speed, maximum (deg/s) | 202 | 3155.000 |  |  |  |
| a | 280 analysis balls: later | share of balls on which the arm peak is the largest of the four (strictly) | 202 | 0.995 |  |  |  |
| a | 280 analysis balls: later | front-knee angle at front-foot contact, minimum (degrees) | 202 | 3.000 |  |  |  |
| a | 280 analysis balls: later | share of balls with front-knee angle at 2 degrees or below | 202 | 0.000 |  |  |  |
| a | 280 analysis balls: later | front-knee angle at front-foot contact, median (degrees) | 202 | 20.000 |  |  |  |
| a | 280 analysis balls: later | ball speed, median (km/h) | 202 | 100.000 |  |  |  |
| a | 280 analysis balls: later | jump-stride approach speed, median (m/s) | 202 | 5.355 |  |  |  |
| a | 280 analysis balls: Raipur | number of balls | 48 | 48 |  |  |  |
| a | 280 analysis balls: Raipur | share of balls with the leading-arm rotation speed field (MaxLeadingArmRotationSpeed) present | 48 | 0.000 |  |  |  |
| a | 280 analysis balls: Raipur | share of balls with the front-thigh speed field (MaxFrontThighSpeed) present | 48 | 0.000 |  |  |  |
| a | 280 analysis balls: Raipur | hip peak rotation speed, median (lo and hi are the 25th and 75th percentiles; deg/s) | 48 | 673.500 | 619.250 | 814.000 |  |
| a | 280 analysis balls: Raipur | hip peak rotation speed, maximum (deg/s) | 48 | 1111.000 |  |  |  |
| a | 280 analysis balls: Raipur | back peak rotation speed, median (lo and hi are the 25th and 75th percentiles; deg/s) | 48 | 949.500 | 704.250 | 1162.250 |  |
| a | 280 analysis balls: Raipur | back peak rotation speed, maximum (deg/s) | 48 | 1762.000 |  |  |  |
| a | 280 analysis balls: Raipur | shoulder peak rotation speed, median (lo and hi are the 25th and 75th percentiles; deg/s) | 48 | 952.500 | 737.500 | 1200.500 |  |
| a | 280 analysis balls: Raipur | shoulder peak rotation speed, maximum (deg/s) | 48 | 1713.000 |  |  |  |
| a | 280 analysis balls: Raipur | arm peak rotation speed, median (lo and hi are the 25th and 75th percentiles; deg/s) | 48 | 1376.500 | 1214.000 | 1601.750 |  |
| a | 280 analysis balls: Raipur | arm peak rotation speed, maximum (deg/s) | 48 | 1793.000 |  |  |  |
| a | 280 analysis balls: Raipur | share of balls on which the arm peak is the largest of the four (strictly) | 48 | 0.792 |  |  |  |
| a | 280 analysis balls: Raipur | front-knee angle at front-foot contact, minimum (degrees) | 48 | 0.000 |  |  |  |
| a | 280 analysis balls: Raipur | share of balls with front-knee angle at 2 degrees or below | 48 | 0.042 |  |  |  |
| a | 280 analysis balls: Raipur | front-knee angle at front-foot contact, median (degrees) | 48 | 20.000 |  |  |  |
| a | 280 analysis balls: Raipur | ball speed, median (km/h) | 48 | 99.500 |  |  |  |
| a | 280 analysis balls: Raipur | jump-stride approach speed, median (m/s) | 48 | 5.805 |  |  |  |
| a | 280 analysis balls: Delhi | number of balls | 30 | 30 |  |  |  |
| a | 280 analysis balls: Delhi | share of balls with the leading-arm rotation speed field (MaxLeadingArmRotationSpeed) present | 30 | 0.000 |  |  |  |
| a | 280 analysis balls: Delhi | share of balls with the front-thigh speed field (MaxFrontThighSpeed) present | 30 | 0.000 |  |  |  |
| a | 280 analysis balls: Delhi | hip peak rotation speed, median (lo and hi are the 25th and 75th percentiles; deg/s) | 30 | 639.000 | 569.250 | 883.500 |  |
| a | 280 analysis balls: Delhi | hip peak rotation speed, maximum (deg/s) | 30 | 1472.000 |  |  |  |
| a | 280 analysis balls: Delhi | back peak rotation speed, median (lo and hi are the 25th and 75th percentiles; deg/s) | 30 | 789.000 | 639.500 | 1014.750 |  |
| a | 280 analysis balls: Delhi | back peak rotation speed, maximum (deg/s) | 30 | 1564.000 |  |  |  |
| a | 280 analysis balls: Delhi | shoulder peak rotation speed, median (lo and hi are the 25th and 75th percentiles; deg/s) | 30 | 687.000 | 538.500 | 800.000 |  |
| a | 280 analysis balls: Delhi | shoulder peak rotation speed, maximum (deg/s) | 30 | 1398.000 |  |  |  |
| a | 280 analysis balls: Delhi | arm peak rotation speed, median (lo and hi are the 25th and 75th percentiles; deg/s) | 30 | 1653.500 | 1547.250 | 1704.500 |  |
| a | 280 analysis balls: Delhi | arm peak rotation speed, maximum (deg/s) | 30 | 1822.000 |  |  |  |
| a | 280 analysis balls: Delhi | share of balls on which the arm peak is the largest of the four (strictly) | 30 | 0.900 |  |  |  |
| a | 280 analysis balls: Delhi | front-knee angle at front-foot contact, minimum (degrees) | 30 | 0.000 |  |  |  |
| a | 280 analysis balls: Delhi | share of balls with front-knee angle at 2 degrees or below | 30 | 0.100 |  |  |  |
| a | 280 analysis balls: Delhi | front-knee angle at front-foot contact, median (degrees) | 30 | 17.000 |  |  |  |
| a | 280 analysis balls: Delhi | ball speed, median (km/h) | 30 | 118.000 |  |  |  |
| a | 280 analysis balls: Delhi | jump-stride approach speed, median (m/s) | 30 | 5.505 |  |  |  |
| a | 280 analysis balls: Bengaluru | number of balls | 142 | 142 |  |  |  |
| a | 280 analysis balls: Bengaluru | share of balls with the leading-arm rotation speed field (MaxLeadingArmRotationSpeed) present | 142 | 1.000 |  |  |  |
| a | 280 analysis balls: Bengaluru | share of balls with the front-thigh speed field (MaxFrontThighSpeed) present | 142 | 1.000 |  |  |  |
| a | 280 analysis balls: Bengaluru | hip peak rotation speed, median (lo and hi are the 25th and 75th percentiles; deg/s) | 142 | 772.500 | 659.250 | 945.750 |  |
| a | 280 analysis balls: Bengaluru | hip peak rotation speed, maximum (deg/s) | 142 | 1683.000 |  |  |  |
| a | 280 analysis balls: Bengaluru | back peak rotation speed, median (lo and hi are the 25th and 75th percentiles; deg/s) | 142 | 699.000 | 581.000 | 887.500 |  |
| a | 280 analysis balls: Bengaluru | back peak rotation speed, maximum (deg/s) | 142 | 1503.000 |  |  |  |
| a | 280 analysis balls: Bengaluru | shoulder peak rotation speed, median (lo and hi are the 25th and 75th percentiles; deg/s) | 142 | 1161.000 | 1016.000 | 1390.000 |  |
| a | 280 analysis balls: Bengaluru | shoulder peak rotation speed, maximum (deg/s) | 142 | 2121.000 |  |  |  |
| a | 280 analysis balls: Bengaluru | arm peak rotation speed, median (lo and hi are the 25th and 75th percentiles; deg/s) | 142 | 2679.000 | 2213.000 | 2956.750 |  |
| a | 280 analysis balls: Bengaluru | arm peak rotation speed, maximum (deg/s) | 142 | 3155.000 |  |  |  |
| a | 280 analysis balls: Bengaluru | share of balls on which the arm peak is the largest of the four (strictly) | 142 | 0.993 |  |  |  |
| a | 280 analysis balls: Bengaluru | front-knee angle at front-foot contact, minimum (degrees) | 142 | 4.000 |  |  |  |
| a | 280 analysis balls: Bengaluru | share of balls with front-knee angle at 2 degrees or below | 142 | 0.000 |  |  |  |
| a | 280 analysis balls: Bengaluru | front-knee angle at front-foot contact, median (degrees) | 142 | 19.500 |  |  |  |
| a | 280 analysis balls: Bengaluru | ball speed, median (km/h) | 142 | 105.500 |  |  |  |
| a | 280 analysis balls: Bengaluru | jump-stride approach speed, median (m/s) | 142 | 5.440 |  |  |  |
| a | 280 analysis balls: Ludhiana | number of balls | 60 | 60 |  |  |  |
| a | 280 analysis balls: Ludhiana | share of balls with the leading-arm rotation speed field (MaxLeadingArmRotationSpeed) present | 60 | 1.000 |  |  |  |
| a | 280 analysis balls: Ludhiana | share of balls with the front-thigh speed field (MaxFrontThighSpeed) present | 60 | 1.000 |  |  |  |
| a | 280 analysis balls: Ludhiana | hip peak rotation speed, median (lo and hi are the 25th and 75th percentiles; deg/s) | 60 | 829.000 | 730.250 | 923.500 |  |
| a | 280 analysis balls: Ludhiana | hip peak rotation speed, maximum (deg/s) | 60 | 1238.000 |  |  |  |
| a | 280 analysis balls: Ludhiana | back peak rotation speed, median (lo and hi are the 25th and 75th percentiles; deg/s) | 60 | 870.000 | 773.500 | 1023.500 |  |
| a | 280 analysis balls: Ludhiana | back peak rotation speed, maximum (deg/s) | 60 | 1407.000 |  |  |  |
| a | 280 analysis balls: Ludhiana | shoulder peak rotation speed, median (lo and hi are the 25th and 75th percentiles; deg/s) | 60 | 1129.500 | 997.250 | 1506.500 |  |
| a | 280 analysis balls: Ludhiana | shoulder peak rotation speed, maximum (deg/s) | 60 | 1992.000 |  |  |  |
| a | 280 analysis balls: Ludhiana | arm peak rotation speed, median (lo and hi are the 25th and 75th percentiles; deg/s) | 60 | 2451.000 | 2010.500 | 2804.750 |  |
| a | 280 analysis balls: Ludhiana | arm peak rotation speed, maximum (deg/s) | 60 | 3063.000 |  |  |  |
| a | 280 analysis balls: Ludhiana | share of balls on which the arm peak is the largest of the four (strictly) | 60 | 1.000 |  |  |  |
| a | 280 analysis balls: Ludhiana | front-knee angle at front-foot contact, minimum (degrees) | 60 | 3.000 |  |  |  |
| a | 280 analysis balls: Ludhiana | share of balls with front-knee angle at 2 degrees or below | 60 | 0.000 |  |  |  |
| a | 280 analysis balls: Ludhiana | front-knee angle at front-foot contact, median (degrees) | 60 | 21.000 |  |  |  |
| a | 280 analysis balls: Ludhiana | ball speed, median (km/h) | 60 | 89.500 |  |  |  |
| a | 280 analysis balls: Ludhiana | jump-stride approach speed, median (m/s) | 60 | 5.145 |  |  |  |
| a | 280 analysis balls: later over earlier | hip peak rotation speed, ratio of later to earlier, median | 280 | 1.193 |  |  |  |
| a | 280 analysis balls: later over earlier | hip peak rotation speed, ratio of later to earlier, 75th percentile | 280 | 1.132 |  |  |  |
| a | 280 analysis balls: later over earlier | hip peak rotation speed, ratio of later to earlier, 95th percentile | 280 | 1.133 |  |  |  |
| a | 280 analysis balls: later over earlier | hip peak rotation speed, ratio of later to earlier, 99th percentile | 280 | 1.067 |  |  |  |
| a | 280 analysis balls: later over earlier | hip peak rotation speed, ratio of later to earlier, maximum | 280 | 1.143 |  |  |  |
| a | 280 analysis balls: later over earlier | back peak rotation speed, ratio of later to earlier, median | 280 | 0.895 |  |  |  |
| a | 280 analysis balls: later over earlier | back peak rotation speed, ratio of later to earlier, 75th percentile | 280 | 0.828 |  |  |  |
| a | 280 analysis balls: later over earlier | back peak rotation speed, ratio of later to earlier, 95th percentile | 280 | 0.757 |  |  |  |
| a | 280 analysis balls: later over earlier | back peak rotation speed, ratio of later to earlier, 99th percentile | 280 | 0.802 |  |  |  |
| a | 280 analysis balls: later over earlier | back peak rotation speed, ratio of later to earlier, maximum | 280 | 0.853 |  |  |  |
| a | 280 analysis balls: later over earlier | shoulder peak rotation speed, ratio of later to earlier, median | 280 | 1.416 |  |  |  |
| a | 280 analysis balls: later over earlier | shoulder peak rotation speed, ratio of later to earlier, 75th percentile | 280 | 1.344 |  |  |  |
| a | 280 analysis balls: later over earlier | shoulder peak rotation speed, ratio of later to earlier, 95th percentile | 280 | 1.263 |  |  |  |
| a | 280 analysis balls: later over earlier | shoulder peak rotation speed, ratio of later to earlier, 99th percentile | 280 | 1.199 |  |  |  |
| a | 280 analysis balls: later over earlier | shoulder peak rotation speed, ratio of later to earlier, maximum | 280 | 1.238 |  |  |  |
| a | 280 analysis balls: later over earlier | arm peak rotation speed, ratio of later to earlier, median | 280 | 1.714 |  |  |  |
| a | 280 analysis balls: later over earlier | arm peak rotation speed, ratio of later to earlier, 75th percentile | 280 | 1.738 |  |  |  |
| a | 280 analysis balls: later over earlier | arm peak rotation speed, ratio of later to earlier, 95th percentile | 280 | 1.754 |  |  |  |
| a | 280 analysis balls: later over earlier | arm peak rotation speed, ratio of later to earlier, 99th percentile | 280 | 1.742 |  |  |  |
| a | 280 analysis balls: later over earlier | arm peak rotation speed, ratio of later to earlier, maximum | 280 | 1.732 |  |  |  |
| a | 280 analysis balls: constant | square root of 3 |  | 1.732 |  |  |  |
| a | all 463 suit rows: earlier | number of balls | 154 | 154 |  |  |  |
| a | all 463 suit rows: earlier | share of balls with the leading-arm rotation speed field (MaxLeadingArmRotationSpeed) present | 154 | 0.000 |  |  |  |
| a | all 463 suit rows: earlier | share of balls with the front-thigh speed field (MaxFrontThighSpeed) present | 154 | 0.000 |  |  |  |
| a | all 463 suit rows: earlier | hip peak rotation speed, median (lo and hi are the 25th and 75th percentiles; deg/s) | 154 | 681.000 | 601.500 | 855.750 |  |
| a | all 463 suit rows: earlier | hip peak rotation speed, maximum (deg/s) | 154 | 1772.000 |  |  |  |
| a | all 463 suit rows: earlier | back peak rotation speed, median (lo and hi are the 25th and 75th percentiles; deg/s) | 154 | 803.500 | 659.500 | 1057.250 |  |
| a | all 463 suit rows: earlier | back peak rotation speed, maximum (deg/s) | 154 | 1762.000 |  |  |  |
| a | all 463 suit rows: earlier | shoulder peak rotation speed, median (lo and hi are the 25th and 75th percentiles; deg/s) | 154 | 810.000 | 627.500 | 1062.250 |  |
| a | all 463 suit rows: earlier | shoulder peak rotation speed, maximum (deg/s) | 154 | 1760.000 |  |  |  |
| a | all 463 suit rows: earlier | arm peak rotation speed, median (lo and hi are the 25th and 75th percentiles; deg/s) | 154 | 1580.000 | 1283.750 | 1697.000 |  |
| a | all 463 suit rows: earlier | arm peak rotation speed, maximum (deg/s) | 154 | 1822.000 |  |  |  |
| a | all 463 suit rows: earlier | share of balls on which the arm peak is the largest of the four (strictly) | 154 | 0.851 |  |  |  |
| a | all 463 suit rows: earlier | front-knee angle at front-foot contact, minimum (degrees) | 154 | 0.000 |  |  |  |
| a | all 463 suit rows: earlier | share of balls with front-knee angle at 2 degrees or below | 154 | 0.078 |  |  |  |
| a | all 463 suit rows: earlier | front-knee angle at front-foot contact, median (degrees) | 154 | 19.000 |  |  |  |
| a | all 463 suit rows: earlier | ball speed, median (km/h) | 80 | 106.000 |  |  |  |
| a | all 463 suit rows: earlier | jump-stride approach speed, median (m/s) | 154 | 5.650 |  |  |  |
| a | all 463 suit rows: later | number of balls | 309 | 309 |  |  |  |
| a | all 463 suit rows: later | share of balls with the leading-arm rotation speed field (MaxLeadingArmRotationSpeed) present | 309 | 1.000 |  |  |  |
| a | all 463 suit rows: later | share of balls with the front-thigh speed field (MaxFrontThighSpeed) present | 309 | 1.000 |  |  |  |
| a | all 463 suit rows: later | hip peak rotation speed, median (lo and hi are the 25th and 75th percentiles; deg/s) | 309 | 783.000 | 667.000 | 937.000 |  |
| a | all 463 suit rows: later | hip peak rotation speed, maximum (deg/s) | 309 | 1683.000 |  |  |  |
| a | all 463 suit rows: later | back peak rotation speed, median (lo and hi are the 25th and 75th percentiles; deg/s) | 309 | 771.000 | 605.000 | 937.000 |  |
| a | all 463 suit rows: later | back peak rotation speed, maximum (deg/s) | 309 | 1650.000 |  |  |  |
| a | all 463 suit rows: later | shoulder peak rotation speed, median (lo and hi are the 25th and 75th percentiles; deg/s) | 309 | 1145.000 | 1009.000 | 1385.000 |  |
| a | all 463 suit rows: later | shoulder peak rotation speed, maximum (deg/s) | 309 | 2121.000 |  |  |  |
| a | all 463 suit rows: later | arm peak rotation speed, median (lo and hi are the 25th and 75th percentiles; deg/s) | 309 | 2619.000 | 2156.000 | 2907.000 |  |
| a | all 463 suit rows: later | arm peak rotation speed, maximum (deg/s) | 309 | 3155.000 |  |  |  |
| a | all 463 suit rows: later | share of balls on which the arm peak is the largest of the four (strictly) | 309 | 0.997 |  |  |  |
| a | all 463 suit rows: later | front-knee angle at front-foot contact, minimum (degrees) | 309 | 3.000 |  |  |  |
| a | all 463 suit rows: later | share of balls with front-knee angle at 2 degrees or below | 309 | 0.000 |  |  |  |
| a | all 463 suit rows: later | front-knee angle at front-foot contact, median (degrees) | 309 | 20.000 |  |  |  |
| a | all 463 suit rows: later | ball speed, median (km/h) | 209 | 100.000 |  |  |  |
| a | all 463 suit rows: later | jump-stride approach speed, median (m/s) | 309 | 5.360 |  |  |  |
| a | all 463 suit rows: Raipur | number of balls | 89 | 89 |  |  |  |
| a | all 463 suit rows: Raipur | share of balls with the leading-arm rotation speed field (MaxLeadingArmRotationSpeed) present | 89 | 0.000 |  |  |  |
| a | all 463 suit rows: Raipur | share of balls with the front-thigh speed field (MaxFrontThighSpeed) present | 89 | 0.000 |  |  |  |
| a | all 463 suit rows: Raipur | hip peak rotation speed, median (lo and hi are the 25th and 75th percentiles; deg/s) | 89 | 670.000 | 611.000 | 798.000 |  |
| a | all 463 suit rows: Raipur | hip peak rotation speed, maximum (deg/s) | 89 | 1111.000 |  |  |  |
| a | all 463 suit rows: Raipur | back peak rotation speed, median (lo and hi are the 25th and 75th percentiles; deg/s) | 89 | 807.000 | 664.000 | 1067.000 |  |
| a | all 463 suit rows: Raipur | back peak rotation speed, maximum (deg/s) | 89 | 1762.000 |  |  |  |
| a | all 463 suit rows: Raipur | shoulder peak rotation speed, median (lo and hi are the 25th and 75th percentiles; deg/s) | 89 | 960.000 | 712.000 | 1180.000 |  |
| a | all 463 suit rows: Raipur | shoulder peak rotation speed, maximum (deg/s) | 89 | 1760.000 |  |  |  |
| a | all 463 suit rows: Raipur | arm peak rotation speed, median (lo and hi are the 25th and 75th percentiles; deg/s) | 89 | 1497.000 | 1252.000 | 1621.000 |  |
| a | all 463 suit rows: Raipur | arm peak rotation speed, maximum (deg/s) | 89 | 1822.000 |  |  |  |
| a | all 463 suit rows: Raipur | share of balls on which the arm peak is the largest of the four (strictly) | 89 | 0.843 |  |  |  |
| a | all 463 suit rows: Raipur | front-knee angle at front-foot contact, minimum (degrees) | 89 | 0.000 |  |  |  |
| a | all 463 suit rows: Raipur | share of balls with front-knee angle at 2 degrees or below | 89 | 0.034 |  |  |  |
| a | all 463 suit rows: Raipur | front-knee angle at front-foot contact, median (degrees) | 89 | 21.000 |  |  |  |
| a | all 463 suit rows: Raipur | ball speed, median (km/h) | 50 | 99.500 |  |  |  |
| a | all 463 suit rows: Raipur | jump-stride approach speed, median (m/s) | 89 | 5.820 |  |  |  |
| a | all 463 suit rows: Delhi | number of balls | 65 | 65 |  |  |  |
| a | all 463 suit rows: Delhi | share of balls with the leading-arm rotation speed field (MaxLeadingArmRotationSpeed) present | 65 | 0.000 |  |  |  |
| a | all 463 suit rows: Delhi | share of balls with the front-thigh speed field (MaxFrontThighSpeed) present | 65 | 0.000 |  |  |  |
| a | all 463 suit rows: Delhi | hip peak rotation speed, median (lo and hi are the 25th and 75th percentiles; deg/s) | 65 | 752.000 | 578.000 | 996.000 |  |
| a | all 463 suit rows: Delhi | hip peak rotation speed, maximum (deg/s) | 65 | 1772.000 |  |  |  |
| a | all 463 suit rows: Delhi | back peak rotation speed, median (lo and hi are the 25th and 75th percentiles; deg/s) | 65 | 798.000 | 656.000 | 1037.000 |  |
| a | all 463 suit rows: Delhi | back peak rotation speed, maximum (deg/s) | 65 | 1564.000 |  |  |  |
| a | all 463 suit rows: Delhi | shoulder peak rotation speed, median (lo and hi are the 25th and 75th percentiles; deg/s) | 65 | 691.000 | 538.000 | 842.000 |  |
| a | all 463 suit rows: Delhi | shoulder peak rotation speed, maximum (deg/s) | 65 | 1575.000 |  |  |  |
| a | all 463 suit rows: Delhi | arm peak rotation speed, median (lo and hi are the 25th and 75th percentiles; deg/s) | 65 | 1678.000 | 1336.000 | 1739.000 |  |
| a | all 463 suit rows: Delhi | arm peak rotation speed, maximum (deg/s) | 65 | 1822.000 |  |  |  |
| a | all 463 suit rows: Delhi | share of balls on which the arm peak is the largest of the four (strictly) | 65 | 0.862 |  |  |  |
| a | all 463 suit rows: Delhi | front-knee angle at front-foot contact, minimum (degrees) | 65 | 0.000 |  |  |  |
| a | all 463 suit rows: Delhi | share of balls with front-knee angle at 2 degrees or below | 65 | 0.138 |  |  |  |
| a | all 463 suit rows: Delhi | front-knee angle at front-foot contact, median (degrees) | 65 | 15.000 |  |  |  |
| a | all 463 suit rows: Delhi | ball speed, median (km/h) | 30 | 118.000 |  |  |  |
| a | all 463 suit rows: Delhi | jump-stride approach speed, median (m/s) | 65 | 5.510 |  |  |  |
| a | all 463 suit rows: Bengaluru | number of balls | 225 | 225 |  |  |  |
| a | all 463 suit rows: Bengaluru | share of balls with the leading-arm rotation speed field (MaxLeadingArmRotationSpeed) present | 225 | 1.000 |  |  |  |
| a | all 463 suit rows: Bengaluru | share of balls with the front-thigh speed field (MaxFrontThighSpeed) present | 225 | 1.000 |  |  |  |
| a | all 463 suit rows: Bengaluru | hip peak rotation speed, median (lo and hi are the 25th and 75th percentiles; deg/s) | 225 | 757.000 | 640.000 | 943.000 |  |
| a | all 463 suit rows: Bengaluru | hip peak rotation speed, maximum (deg/s) | 225 | 1683.000 |  |  |  |
| a | all 463 suit rows: Bengaluru | back peak rotation speed, median (lo and hi are the 25th and 75th percentiles; deg/s) | 225 | 700.000 | 586.000 | 912.000 |  |
| a | all 463 suit rows: Bengaluru | back peak rotation speed, maximum (deg/s) | 225 | 1650.000 |  |  |  |
| a | all 463 suit rows: Bengaluru | shoulder peak rotation speed, median (lo and hi are the 25th and 75th percentiles; deg/s) | 225 | 1151.000 | 1009.000 | 1365.000 |  |
| a | all 463 suit rows: Bengaluru | shoulder peak rotation speed, maximum (deg/s) | 225 | 2121.000 |  |  |  |
| a | all 463 suit rows: Bengaluru | arm peak rotation speed, median (lo and hi are the 25th and 75th percentiles; deg/s) | 225 | 2636.000 | 2183.000 | 2897.000 |  |
| a | all 463 suit rows: Bengaluru | arm peak rotation speed, maximum (deg/s) | 225 | 3155.000 |  |  |  |
| a | all 463 suit rows: Bengaluru | share of balls on which the arm peak is the largest of the four (strictly) | 225 | 0.996 |  |  |  |
| a | all 463 suit rows: Bengaluru | front-knee angle at front-foot contact, minimum (degrees) | 225 | 3.000 |  |  |  |
| a | all 463 suit rows: Bengaluru | share of balls with front-knee angle at 2 degrees or below | 225 | 0.000 |  |  |  |
| a | all 463 suit rows: Bengaluru | front-knee angle at front-foot contact, median (degrees) | 225 | 19.000 |  |  |  |
| a | all 463 suit rows: Bengaluru | ball speed, median (km/h) | 145 | 106.000 |  |  |  |
| a | all 463 suit rows: Bengaluru | jump-stride approach speed, median (m/s) | 225 | 5.420 |  |  |  |
| a | all 463 suit rows: Ludhiana | number of balls | 84 | 84 |  |  |  |
| a | all 463 suit rows: Ludhiana | share of balls with the leading-arm rotation speed field (MaxLeadingArmRotationSpeed) present | 84 | 1.000 |  |  |  |
| a | all 463 suit rows: Ludhiana | share of balls with the front-thigh speed field (MaxFrontThighSpeed) present | 84 | 1.000 |  |  |  |
| a | all 463 suit rows: Ludhiana | hip peak rotation speed, median (lo and hi are the 25th and 75th percentiles; deg/s) | 84 | 820.000 | 731.250 | 931.250 |  |
| a | all 463 suit rows: Ludhiana | hip peak rotation speed, maximum (deg/s) | 84 | 1238.000 |  |  |  |
| a | all 463 suit rows: Ludhiana | back peak rotation speed, median (lo and hi are the 25th and 75th percentiles; deg/s) | 84 | 888.500 | 775.000 | 1023.000 |  |
| a | all 463 suit rows: Ludhiana | back peak rotation speed, maximum (deg/s) | 84 | 1407.000 |  |  |  |
| a | all 463 suit rows: Ludhiana | shoulder peak rotation speed, median (lo and hi are the 25th and 75th percentiles; deg/s) | 84 | 1133.000 | 1001.750 | 1394.750 |  |
| a | all 463 suit rows: Ludhiana | shoulder peak rotation speed, maximum (deg/s) | 84 | 1992.000 |  |  |  |
| a | all 463 suit rows: Ludhiana | arm peak rotation speed, median (lo and hi are the 25th and 75th percentiles; deg/s) | 84 | 2512.000 | 2147.250 | 2908.750 |  |
| a | all 463 suit rows: Ludhiana | arm peak rotation speed, maximum (deg/s) | 84 | 3106.000 |  |  |  |
| a | all 463 suit rows: Ludhiana | share of balls on which the arm peak is the largest of the four (strictly) | 84 | 1.000 |  |  |  |
| a | all 463 suit rows: Ludhiana | front-knee angle at front-foot contact, minimum (degrees) | 84 | 3.000 |  |  |  |
| a | all 463 suit rows: Ludhiana | share of balls with front-knee angle at 2 degrees or below | 84 | 0.000 |  |  |  |
| a | all 463 suit rows: Ludhiana | front-knee angle at front-foot contact, median (degrees) | 84 | 23.000 |  |  |  |
| a | all 463 suit rows: Ludhiana | ball speed, median (km/h) | 64 | 90.000 |  |  |  |
| a | all 463 suit rows: Ludhiana | jump-stride approach speed, median (m/s) | 84 | 5.185 |  |  |  |
| a | all 463 suit rows: later over earlier | hip peak rotation speed, ratio of later to earlier, median | 463 | 1.150 |  |  |  |
| a | all 463 suit rows: later over earlier | hip peak rotation speed, ratio of later to earlier, 75th percentile | 463 | 1.095 |  |  |  |
| a | all 463 suit rows: later over earlier | hip peak rotation speed, ratio of later to earlier, 95th percentile | 463 | 0.983 |  |  |  |
| a | all 463 suit rows: later over earlier | hip peak rotation speed, ratio of later to earlier, 99th percentile | 463 | 1.012 |  |  |  |
| a | all 463 suit rows: later over earlier | hip peak rotation speed, ratio of later to earlier, maximum | 463 | 0.950 |  |  |  |
| a | all 463 suit rows: later over earlier | back peak rotation speed, ratio of later to earlier, median | 463 | 0.960 |  |  |  |
| a | all 463 suit rows: later over earlier | back peak rotation speed, ratio of later to earlier, 75th percentile | 463 | 0.886 |  |  |  |
| a | all 463 suit rows: later over earlier | back peak rotation speed, ratio of later to earlier, 95th percentile | 463 | 0.775 |  |  |  |
| a | all 463 suit rows: later over earlier | back peak rotation speed, ratio of later to earlier, 99th percentile | 463 | 0.856 |  |  |  |
| a | all 463 suit rows: later over earlier | back peak rotation speed, ratio of later to earlier, maximum | 463 | 0.936 |  |  |  |
| a | all 463 suit rows: later over earlier | shoulder peak rotation speed, ratio of later to earlier, median | 463 | 1.414 |  |  |  |
| a | all 463 suit rows: later over earlier | shoulder peak rotation speed, ratio of later to earlier, 75th percentile | 463 | 1.304 |  |  |  |
| a | all 463 suit rows: later over earlier | shoulder peak rotation speed, ratio of later to earlier, 95th percentile | 463 | 1.176 |  |  |  |
| a | all 463 suit rows: later over earlier | shoulder peak rotation speed, ratio of later to earlier, 99th percentile | 463 | 1.166 |  |  |  |
| a | all 463 suit rows: later over earlier | shoulder peak rotation speed, ratio of later to earlier, maximum | 463 | 1.205 |  |  |  |
| a | all 463 suit rows: later over earlier | arm peak rotation speed, ratio of later to earlier, median | 463 | 1.658 |  |  |  |
| a | all 463 suit rows: later over earlier | arm peak rotation speed, ratio of later to earlier, 75th percentile | 463 | 1.713 |  |  |  |
| a | all 463 suit rows: later over earlier | arm peak rotation speed, ratio of later to earlier, 95th percentile | 463 | 1.716 |  |  |  |
| a | all 463 suit rows: later over earlier | arm peak rotation speed, ratio of later to earlier, 99th percentile | 463 | 1.721 |  |  |  |
| a | all 463 suit rows: later over earlier | arm peak rotation speed, ratio of later to earlier, maximum | 463 | 1.732 |  |  |  |
| a | all 463 suit rows: constant | square root of 3 |  | 1.732 |  |  |  |
| b | later version | analysis balls | 202 | 202 |  |  |  |
| b | later version | hip peak rotation speed, median (deg/s) | 202 | 797.000 |  |  |  |
| b | later version | back peak rotation speed, median (deg/s) | 202 | 768.000 |  |  |  |
| b | later version | shoulder peak rotation speed, median (deg/s) | 202 | 1152.500 |  |  |  |
| b | later version | arm peak rotation speed, median (deg/s) | 202 | 2637.500 |  |  |  |
| b | later version | share of balls on which the arm peak is the largest of the four (strictly) | 202 | 0.995 |  |  |  |
| b | later version | share of balls with hip before back | 202 | 0.827 | 0.752 | 0.893 |  |
| b | later version | share of balls with back before arm | 202 | 0.485 | 0.356 | 0.617 |  |
| b | later version | share of balls with hip before arm | 202 | 0.609 | 0.479 | 0.736 |  |
| b | earlier version | analysis balls | 78 | 78 |  |  |  |
| b | earlier version | hip peak rotation speed, median (deg/s) | 78 | 668.000 |  |  |  |
| b | earlier version | back peak rotation speed, median (deg/s) | 78 | 858.000 |  |  |  |
| b | earlier version | shoulder peak rotation speed, median (deg/s) | 78 | 814.000 |  |  |  |
| b | earlier version | arm peak rotation speed, median (deg/s) | 78 | 1539.000 |  |  |  |
| b | earlier version | share of balls on which the arm peak is the largest of the four (strictly) | 78 | 0.833 |  |  |  |
| b | earlier version | share of balls with hip before back | 78 | 0.679 | 0.500 | 0.823 |  |
| b | earlier version | share of balls with back before arm | 78 | 0.577 | 0.453 | 0.704 |  |
| b | earlier version | share of balls with hip before arm | 78 | 0.667 | 0.485 | 0.833 |  |
| b | pooled version | analysis balls | 280 | 280 |  |  |  |
| b | pooled version | hip peak rotation speed, median (deg/s) | 280 | 756.500 |  |  |  |
| b | pooled version | back peak rotation speed, median (deg/s) | 280 | 799.000 |  |  |  |
| b | pooled version | shoulder peak rotation speed, median (deg/s) | 280 | 1097.000 |  |  |  |
| b | pooled version | arm peak rotation speed, median (deg/s) | 280 | 2224.000 |  |  |  |
| b | pooled version | share of balls on which the arm peak is the largest of the four (strictly) | 280 | 0.950 |  |  |  |
| b | pooled version | share of balls with hip before back | 280 | 0.786 | 0.704 | 0.851 |  |
| b | pooled version | share of balls with back before arm | 280 | 0.511 | 0.408 | 0.615 |  |
| b | pooled version | share of balls with hip before arm | 280 | 0.625 | 0.523 | 0.721 |  |
| b | later version, primary bowler count | bowlers always hip first (hip before arm; bowlers with 4 or more balls) | 31 | 11 |  |  |  |
| b | later version, primary bowler count | bowlers always arm first (hip before arm; bowlers with 4 or more balls) | 31 | 2 |  |  |  |
| b | later version, primary bowler count | bowlers changes (hip before arm; bowlers with 4 or more balls) | 31 | 18 |  |  |  |
| b | earlier version, primary bowler count | bowlers always hip first (hip before arm; bowlers with 4 or more balls) | 9 | 2 |  |  |  |
| b | earlier version, primary bowler count | bowlers always arm first (hip before arm; bowlers with 4 or more balls) | 9 | 1 |  |  |  |
| b | earlier version, primary bowler count | bowlers changes (hip before arm; bowlers with 4 or more balls) | 9 | 6 |  |  |  |
| b | pooled version, primary bowler count | bowlers always hip first (hip before arm; bowlers with 4 or more balls) | 40 | 13 |  |  |  |
| b | pooled version, primary bowler count | bowlers always arm first (hip before arm; bowlers with 4 or more balls) | 40 | 3 |  |  |  |
| b | pooled version, primary bowler count | bowlers changes (hip before arm; bowlers with 4 or more balls) | 40 | 24 |  |  |  |
| c | later version | balls and bowlers | 202 | 32 |  |  |  |
| c | later version | bowlers with 4 or more balls (used for consistency of order) | 31 | 31 |  |  |  |
| c | later version | jump-stride approach speed against ball speed, Spearman, workshop means removed | 32 | 0.657 | 0.417 | 0.817 | below 0.001 |
| c | later version | primary mixed model refitted on this version alone, between-bowler approach speed (km/h per m/s) | 202 | 17.680 | 11.352 | 24.008 | below 0.001 |
| c | later version | primary mixed model refitted on this version alone, within-bowler approach speed (km/h per m/s) | 202 | 1.074 | -1.462 | 3.609 | 0.407 |
| c | later version | primary mixed model refitted on this version alone, between-bowler front-knee angle (km/h per degree) | 202 | -0.184 | -0.341 | -0.027 | 0.021 |
| c | later version | primary mixed model refitted on this version alone, within-bowler front-knee angle (km/h per degree) | 202 | 0.016 | -0.047 | 0.078 | 0.626 |
| c | later version | primary mixed model refitted on this version alone, between-bowler trunk flexion (km/h per degree) | 202 | -0.348 | -0.568 | -0.129 | 0.002 |
| c | later version | primary mixed model refitted on this version alone, within-bowler trunk flexion (km/h per degree) | 202 | 0.039 | -0.015 | 0.093 | 0.160 |
| c | later version | held-out mean absolute error, workshop alone (km/h, leave one bowler out) | 32 | 11.824 |  |  |  |
| c | later version | held-out R2 against the leave-one-out grand mean, workshop alone | 32 | 0.031 |  |  |  |
| c | later version | held-out mean absolute error, workshop plus jump-stride approach speed (km/h, leave one bowler out) | 32 | 9.035 |  |  |  |
| c | later version | held-out R2 against the leave-one-out grand mean, workshop plus jump-stride approach speed | 32 | 0.398 |  |  |  |
| c | later version | held-out mean absolute error, grand mean only (km/h) | 32 | 12.146 |  |  |  |
| c | later version | consistency of order (C1) against ball speed, Spearman, workshop means removed | 31 | 0.565 | 0.173 | 0.814 | below 0.001 |
| c | later version | consistency of order (C1) against ball speed with workshop, number of balls and jump-stride approach speed held fixed (partial Spearman) | 31 | 0.384 | -0.021 | 0.711 | 0.044 |
| c | earlier version | balls and bowlers | 78 | 12 |  |  |  |
| c | earlier version | bowlers with 4 or more balls (used for consistency of order) | 9 | 9 |  |  |  |
| c | earlier version | jump-stride approach speed against ball speed, Spearman, workshop means removed | 12 | 0.566 | -0.314 | 0.942 | 0.055 |
| c | earlier version | primary mixed model refitted on this version alone, between-bowler approach speed (km/h per m/s) | 78 | 23.675 | 8.946 | 38.403 | 0.002 |
| c | earlier version | primary mixed model refitted on this version alone, within-bowler approach speed (km/h per m/s) | 78 | 1.706 | -1.339 | 4.751 | 0.272 |
| c | earlier version | primary mixed model refitted on this version alone, between-bowler front-knee angle (km/h per degree) | 78 | -0.237 | -0.593 | 0.119 | 0.193 |
| c | earlier version | primary mixed model refitted on this version alone, within-bowler front-knee angle (km/h per degree) | 78 | 0.027 | -0.049 | 0.102 | 0.488 |
| c | earlier version | primary mixed model refitted on this version alone, between-bowler trunk flexion (km/h per degree) | 78 | -0.113 | -0.261 | 0.036 | 0.137 |
| c | earlier version | primary mixed model refitted on this version alone, within-bowler trunk flexion (km/h per degree) | 78 | 0.024 | -0.054 | 0.101 | 0.549 |
| c | earlier version | held-out mean absolute error, workshop alone (km/h, leave one bowler out) | 12 | 9.899 |  |  |  |
| c | earlier version | held-out R2 against the leave-one-out grand mean, workshop alone | 12 | 0.341 |  |  |  |
| c | earlier version | held-out mean absolute error, workshop plus jump-stride approach speed (km/h, leave one bowler out) | 12 | 8.551 |  |  |  |
| c | earlier version | held-out R2 against the leave-one-out grand mean, workshop plus jump-stride approach speed | 12 | 0.541 |  |  |  |
| c | earlier version | held-out mean absolute error, grand mean only (km/h) | 12 | 12.813 |  |  |  |
| c | earlier version | consistency of order (C1) against ball speed, Spearman, workshop means removed | 9 | 0.176 | -0.784 | 0.860 | 0.651 |
| c | earlier version | consistency of order (C1) against ball speed with workshop, number of balls and jump-stride approach speed held fixed (partial Spearman) | 9 | 0.474 | -1.000 | 1.000 | 0.342 |
| d | later minus earlier | primary mixed model, between-bowler approach speed slope, interaction with later version (km/h per unit) | 280 | -8.630 | -25.546 | 8.286 | 0.317 |
| d | earlier version | primary mixed model, between-bowler approach speed slope in the earlier version (reference term of the interaction model; km/h per unit) | 280 | 26.401 | 10.754 | 42.048 | below 0.001 |
| d | later minus earlier | primary mixed model, front-knee angle (between-bowler) slope, interaction with later version (km/h per unit) | 280 | 0.081 | -0.339 | 0.501 | 0.705 |
| d | earlier version | primary mixed model, front-knee angle (between-bowler) slope in the earlier version (reference term of the interaction model; km/h per unit) | 280 | -0.268 | -0.657 | 0.120 | 0.176 |
| d | later minus earlier | bowler-level regression of ball speed (jump+jump:later+C(ws)), approach speed slope, interaction with later version | 44 | -3.447 | -23.079 | 16.185 | 0.724 |
| d | later minus earlier | bowler-level regression of ball speed (jump+knee+trunk+C(ws)+knee:later), front-knee angle slope, interaction with later version | 44 | 0.072 | -0.356 | 0.500 | 0.735 |
| d | later minus earlier | consistency of order (C1) against ball speed, difference in Spearman correlation (workshop means removed) | 40 | 0.389 | -0.398 | 1.369 | 0.328 |
| e | uncorrected | hip peak size (bowler mean) against ball speed across bowlers, Spearman, workshop means removed | 44 | 0.409 | 0.157 | 0.635 | 0.006 |
| e | uncorrected | back peak size (bowler mean) against ball speed across bowlers, Spearman, workshop means removed | 44 | 0.299 | -0.007 | 0.548 | 0.049 |
| e | uncorrected | shoulder peak size (bowler mean) against ball speed across bowlers, Spearman, workshop means removed | 44 | 0.389 | 0.077 | 0.644 | 0.009 |
| e | uncorrected | arm peak size (bowler mean) against ball speed across bowlers, Spearman, workshop means removed | 44 | 0.341 | 0.039 | 0.591 | 0.024 |
| e | uncorrected | consistency of order (C1) against bowler median arm peak size, Spearman, workshop means removed | 40 | 0.266 | -0.050 | 0.559 | 0.097 |
| e | uncorrected | consistency of order (C1) against bowler median hip peak size, Spearman, workshop means removed | 40 | 0.251 | -0.065 | 0.532 | 0.118 |
| e | uncorrected | consistency of order (C1) against ball speed with workshop, number of balls, jump-stride approach speed, hip peak size and arm peak size held fixed (partial Spearman) | 40 | 0.341 | -0.039 | 0.675 | 0.052 |
| e | (i) arm reading multiplied by the square root of 3 in the earlier version | hip peak size (bowler mean) against ball speed across bowlers, Spearman, workshop means removed | 44 | 0.409 | 0.157 | 0.635 | 0.006 |
| e | (i) arm reading multiplied by the square root of 3 in the earlier version | back peak size (bowler mean) against ball speed across bowlers, Spearman, workshop means removed | 44 | 0.299 | -0.007 | 0.548 | 0.049 |
| e | (i) arm reading multiplied by the square root of 3 in the earlier version | shoulder peak size (bowler mean) against ball speed across bowlers, Spearman, workshop means removed | 44 | 0.389 | 0.077 | 0.644 | 0.009 |
| e | (i) arm reading multiplied by the square root of 3 in the earlier version | arm peak size (bowler mean) against ball speed across bowlers, Spearman, workshop means removed | 44 | 0.282 | 0.006 | 0.573 | 0.064 |
| e | (i) arm reading multiplied by the square root of 3 in the earlier version | consistency of order (C1) against bowler median arm peak size, Spearman, workshop means removed | 40 | 0.289 | -0.040 | 0.575 | 0.070 |
| e | (i) arm reading multiplied by the square root of 3 in the earlier version | consistency of order (C1) against bowler median hip peak size, Spearman, workshop means removed | 40 | 0.251 | -0.065 | 0.532 | 0.118 |
| e | (i) arm reading multiplied by the square root of 3 in the earlier version | consistency of order (C1) against ball speed with workshop, number of balls, jump-stride approach speed, hip peak size and arm peak size held fixed (partial Spearman) | 40 | 0.342 | -0.044 | 0.675 | 0.051 |
| e | (ii) every peak size converted to its percentile rank within workshop, (rank - 0.5) / balls | hip peak size (bowler mean) against ball speed across bowlers, Spearman, workshop means removed | 44 | 0.378 | 0.122 | 0.618 | 0.011 |
| e | (ii) every peak size converted to its percentile rank within workshop, (rank - 0.5) / balls | back peak size (bowler mean) against ball speed across bowlers, Spearman, workshop means removed | 44 | 0.266 | -0.029 | 0.523 | 0.081 |
| e | (ii) every peak size converted to its percentile rank within workshop, (rank - 0.5) / balls | shoulder peak size (bowler mean) against ball speed across bowlers, Spearman, workshop means removed | 44 | 0.400 | 0.092 | 0.640 | 0.007 |
| e | (ii) every peak size converted to its percentile rank within workshop, (rank - 0.5) / balls | arm peak size (bowler mean) against ball speed across bowlers, Spearman, workshop means removed | 44 | 0.294 | 0.019 | 0.593 | 0.053 |
| e | (ii) every peak size converted to its percentile rank within workshop, (rank - 0.5) / balls | consistency of order (C1) against bowler median arm peak size, Spearman, workshop means removed | 40 | 0.252 | -0.044 | 0.583 | 0.116 |
| e | (ii) every peak size converted to its percentile rank within workshop, (rank - 0.5) / balls | consistency of order (C1) against bowler median hip peak size, Spearman, workshop means removed | 40 | 0.223 | -0.052 | 0.510 | 0.166 |
| e | (ii) every peak size converted to its percentile rank within workshop, (rank - 0.5) / balls | consistency of order (C1) against ball speed with workshop, number of balls, jump-stride approach speed, hip peak size and arm peak size held fixed (partial Spearman) | 40 | 0.351 | -0.047 | 0.683 | 0.045 |
| f | all four workshops, readings at 2 degrees or below removed | primary mixed model, between-bowler front-knee angle (km/h per degree), readings at 2 degrees or below removed | 275 | -0.196 | -0.344 | -0.047 | 0.010 |
| f | all four workshops, readings at 2 degrees or below removed | primary mixed model, within-bowler front-knee angle (km/h per degree), readings at 2 degrees or below removed | 275 | 0.020 | -0.030 | 0.071 | 0.425 |

Note. Scheme D (44 bowlers) wherever a bowler count applies; parts a and b do not depend on it. The earlier export version holds Raipur and Delhi (12 bowlers, 78 analysis balls) and the later version Bengaluru and Ludhiana (32 bowlers, 202 analysis balls). Lower and upper are 95% intervals where the measure is an estimate with an interval, and the 25th and 75th percentiles for the median rows in part a; the file's notes column says which for each row. In part b the intervals are bootstrap intervals over capture sessions. In part c, n is the number of bowlers for the bowler-level rows and the number of balls for the mixed-model rows. In part e the arm reading is put on one scale in two ways: by multiplying it by the square root of 3 in the earlier version (i) and by converting every peak size to its percentile rank within workshop (ii). Parts c to f in the other three bowler counts (A, B and C) are in the source file.

Source: 30_Export_version.csv, sections a to f, primary scheme. Estimates and bounds are rounded to three decimals and p values to three decimals. The notes column of the file gives the method for each row and is not repeated here. Section g of the file (the workshop dates and the counts of balls and bowlers by version) is not tabled here.

## Number of tests

Text moved from the appendix, which has a shortened version in Appendix E.

The script produces 1,582 p-values in all: 80 main-model terms, 40 planned bowler-level tests, 569 in screens with false-discovery correction, 438 sensitivity variants and 455 in exploratory analyses. Most are the same tests repeated under different bowler counts and ball sets. Benjamini-Hochberg correction applies within the 52-measure screen, the residual screen after approach speed, and the families of order and consistency tests. The main model and the planned bowler-level tests are uncorrected. The four expectations are the primary tests, and everything else, including the consistency finding, is exploratory. The full log is released with the script.

## References cited in these tables

Bull H, Alway P, Felton P, King M (2026) The influence of the pre-delivery stride on subsequent fast bowling technique in elite male cricketers. Journal of Sports Sciences 44(8): 1080-1088. [https://doi.org/10.1080/02640414.2026.2631333](https://doi.org/10.1080/02640414.2026.2631333)

Felton PJ, Lister SL, Worthington PJ, King MA (2019) Comparison of biomechanical characteristics between male and female elite fast bowlers. Journal of Sports Sciences 37(6): 665-670. [https://doi.org/10.1080/02640414.2018.1522700](https://doi.org/10.1080/02640414.2018.1522700)

Ferdinands RED, Kersting UG, Marshall RN (2013) Kinematic and kinetic energy analysis of segmental sequencing in cricket fast bowling. Sports Technology 6(1): 10-21. [https://doi.org/10.1080/19346182.2012.737800](https://doi.org/10.1080/19346182.2012.737800)

Glazier PS, Paradisis GP, Cooper S-M (2000) Anthropometric and kinematic influences on release speed in men's fast-medium bowling. Journal of Sports Sciences 18(12): 1013-1021. [https://doi.org/10.1080/026404100446810](https://doi.org/10.1080/026404100446810)

Middleton KJ (2011) Mechanical strategies for the development of ball release velocity in cricket fast bowling: the interaction, variation and simulation of execution and outcome parameters. PhD thesis, University of Western Australia, School of Sport Science, Exercise and Health. No DOI or web link is available.

Woolmer R, Noakes T, Moffett H (2010) Bob Woolmer on bowling. London: New Holland Publishers (UK). ISBN 978-1-84773-750-2.

Worthington PJ, King MA, Ranson CA (2013) Relationships between fast bowling technique and ball release speed in cricket. Journal of Applied Biomechanics 29(1): 78-84. [https://doi.org/10.1123/jab.29.1.78](https://doi.org/10.1123/jab.29.1.78)
