# Per-frame punch kinetics from each run's motion_packet/joints_full.csv (final FK joints), computed by Claude 2026-12-31
Columns: wrist speed = |dW|*24; elbow interior = angle shoulder-elbow-wrist (180 = straight); lateral offset = distance of the wrist from the straight line shoulder->target head; yaw = horizontal angle of the L->R hip / L->R shoulder line; sep = shoulder yaw minus pelvis yaw (hip-shoulder separation).
Fingers are NOT in joints_full; the hand-layer row gives fingertip distances at contact from the engine's hand_layer.json.

## 2319 ENG-20261230-SWEEP-d17e-s17e-2319
strike clips: ['pexels_7780185_left_fighter_0076_punch', 'pexels_7780185_left_fighter_0076_punch']
hand layer at contact (fingertip distances): {"A": [{"strike": 0, "kind": "hit", "effector": "r_fist", "frame": 41, "fingertips_cm": {"index": 3.62, "middle": 3.51, "ring": 3.43, "pinky": 3.6, "thumb": 4.28}}], "B": [{"strike": 1, "kind": "hit", "effector": "r_fist", "frame": 41, "fingertips_cm": {"index": 3.62, "middle": 3.51, "ring": 3.43, "pinky": 3.6, "thumb": 4.28}}]}

### attacker A -> B, contact f41, touched HeadBase gap 0.39 cm (contact)
f | wrist speed m/s | elbow interior deg | wrist-to-target-head m | wrist height - shoulder height m | wrist lateral offset from shoulder->target line m | pelvis yaw deg | shoulder yaw deg | sep (shoulder-pelvis) deg
25 | 0.32 | 50 | 1.768 | -0.081 | 0.099 | -92 | -88 | +4
26 | 0.88 | 55 | 1.711 | -0.100 | 0.115 | -95 | -92 | +4
27 | 0.85 | 61 | 1.657 | -0.121 | 0.134 | -99 | -96 | +3
28 | 2.00 | 73 | 1.548 | -0.153 | 0.166 | -102 | -100 | +2
29 | 1.90 | 85 | 1.451 | -0.187 | 0.204 | -106 | -105 | +1
30 | 2.03 | 94 | 1.343 | -0.204 | 0.228 | -109 | -109 | +0
31 | 1.98 | 103 | 1.242 | -0.220 | 0.253 | -113 | -113 | -1
32 | 2.78 | 104 | 1.073 | -0.212 | 0.260 | -117 | -118 | -2
33 | 4.40 | 142 | 0.887 | -0.161 | 0.223 | -116 | -117 | -1
34 | 5.08 | 177 | 0.738 | -0.034 | 0.080 | -114 | -115 | -1
35 | 3.15 | 155 | 0.548 | -0.039 | 0.085 | -107 | -105 | +2
36 | 2.42 | 130 | 0.409 | -0.047 | 0.109 | -100 | -92 | +8
37 | 3.14 | 120 | 0.374 | +0.021 | 0.123 | -92 | -82 | +10
38 | 2.67 | 111 | 0.394 | +0.081 | 0.182 | -85 | -73 | +12
39 | 3.11 | 143 | 0.327 | +0.126 | 0.195 | -82 | -69 | +13
40 | 2.20 | 177 | 0.318 | +0.175 | 0.220 | -80 | -66 | +14
41 | 6.39 | 177 | 0.259 | +0.070 | 0.031 | -76 | -62 | +14
42 | 0.00 | 177 | 0.259 | +0.070 | 0.031 | -76 | -62 | +14
43 | 0.00 | 177 | 0.259 | +0.070 | 0.031 | -76 | -62 | +14
44 | 0.00 | 177 | 0.259 | +0.070 | 0.031 | -76 | -62 | +14
45 | 5.90 | 145 | 0.428 | +0.036 | 0.209 | -64 | -51 | +13
SUMMARY: peak wrist speed 6.39 m/s at f41 (contact f41); path f33->f41: length 1.173 m, chord 0.788 m, straightness 0.67, max deviation from chord 27.3 cm; elbow at contact 177 deg

### attacker B -> A, contact f41, touched HeadBase gap 0.5 cm (contact)
f | wrist speed m/s | elbow interior deg | wrist-to-target-head m | wrist height - shoulder height m | wrist lateral offset from shoulder->target line m | pelvis yaw deg | shoulder yaw deg | sep (shoulder-pelvis) deg
25 | 0.30 | 50 | 1.766 | -0.084 | 0.099 | 88 | 93 | +5
26 | 0.91 | 56 | 1.708 | -0.102 | 0.115 | 85 | 88 | +4
27 | 0.88 | 61 | 1.653 | -0.121 | 0.133 | 81 | 84 | +3
28 | 1.99 | 73 | 1.541 | -0.149 | 0.163 | 78 | 80 | +2
29 | 1.89 | 85 | 1.438 | -0.178 | 0.197 | 74 | 75 | +1
30 | 2.01 | 94 | 1.330 | -0.193 | 0.220 | 71 | 71 | +0
31 | 1.95 | 103 | 1.225 | -0.208 | 0.245 | 67 | 67 | -1
32 | 2.37 | 104 | 1.053 | -0.203 | 0.251 | 63 | 62 | -1
33 | 3.01 | 142 | 0.883 | -0.176 | 0.227 | 65 | 63 | -1
34 | 2.88 | 177 | 0.750 | -0.087 | 0.129 | 66 | 64 | -1
35 | 1.69 | 177 | 0.573 | -0.126 | 0.170 | 73 | 73 | -1
36 | 1.26 | 177 | 0.436 | -0.169 | 0.207 | 80 | 81 | +1
37 | 3.51 | 163 | 0.327 | -0.084 | 0.149 | 88 | 89 | +1
38 | 3.95 | 146 | 0.324 | -0.020 | 0.191 | 95 | 97 | +2
39 | 1.79 | 149 | 0.286 | +0.030 | 0.192 | 98 | 100 | +2
40 | 0.96 | 152 | 0.241 | +0.058 | 0.174 | 100 | 103 | +3
41 | 2.16 | 128 | 0.280 | -0.037 | 0.067 | 104 | 107 | +4
42 | 0.00 | 128 | 0.280 | -0.037 | 0.067 | 104 | 107 | +4
43 | 0.00 | 128 | 0.280 | -0.037 | 0.067 | 104 | 107 | +4
44 | 0.00 | 128 | 0.280 | -0.037 | 0.067 | 104 | 107 | +4
45 | 3.22 | 125 | 0.371 | -0.102 | 0.134 | 116 | 120 | +4
SUMMARY: peak wrist speed 3.95 m/s at f38 (contact f41); path f33->f41: length 0.758 m, chord 0.432 m, straightness 0.57, max deviation from chord 12.2 cm; elbow at contact 128 deg

## 0438 ENG-20261231-BLR2-BL2-d17e-manny2-0438
strike clips: ['pexels_7780185_right_fighter_0036_punch']
hand layer at contact (fingertip distances): {"A": [{"strike": 0, "kind": "hit", "effector": "r_fist", "frame": 42, "fingertips_cm": {"index": 9.79, "middle": 10.55, "ring": 8.98, "pinky": 7.78, "thumb": 5.91}}], "B": null}

### attacker A -> B, contact f42, touched HeadBase gap 0.43 cm (contact)
f | wrist speed m/s | elbow interior deg | wrist-to-target-head m | wrist height - shoulder height m | wrist lateral offset from shoulder->target line m | pelvis yaw deg | shoulder yaw deg | sep (shoulder-pelvis) deg
26 | 1.81 | 53 | 1.713 | -0.080 | 0.116 | -86 | -82 | +4
27 | 1.80 | 56 | 1.641 | -0.073 | 0.122 | -82 | -79 | +3
28 | 3.61 | 64 | 1.497 | -0.056 | 0.138 | -75 | -72 | +3
29 | 3.44 | 71 | 1.362 | -0.033 | 0.161 | -68 | -66 | +2
30 | 6.27 | 79 | 1.110 | +0.039 | 0.213 | -53 | -52 | +1
31 | 2.49 | 77 | 1.008 | +0.045 | 0.223 | -46 | -44 | +2
32 | 2.48 | 74 | 0.907 | +0.049 | 0.229 | -38 | -37 | +1
33 | 2.18 | 77 | 0.833 | +0.025 | 0.244 | -30 | -29 | +2
34 | 2.03 | 81 | 0.769 | -0.001 | 0.261 | -22 | -21 | +2
35 | 0.76 | 71 | 0.778 | -0.036 | 0.242 | -15 | -12 | +3
36 | 0.85 | 62 | 0.806 | -0.064 | 0.215 | -8 | -4 | +4
37 | 0.00 | 62 | 0.806 | -0.064 | 0.215 | -8 | -4 | +4
38 | 0.22 | 66 | 0.751 | -0.077 | 0.229 | -3 | -0 | +3
39 | 0.76 | 71 | 0.717 | -0.094 | 0.243 | 1 | 4 | +3
40 | 4.26 | 94 | 0.468 | -0.232 | 0.280 | 3 | 6 | +3
41 | 2.68 | 108 | 0.255 | -0.210 | 0.156 | 2 | 5 | +2
42 | 3.93 | 121 | 0.263 | -0.052 | 0.040 | 0 | 2 | +2
43 | 0.00 | 121 | 0.263 | -0.052 | 0.040 | 0 | 2 | +2
44 | 0.00 | 121 | 0.263 | -0.052 | 0.040 | 0 | 2 | +2
45 | 0.00 | 121 | 0.263 | -0.052 | 0.040 | 0 | 2 | +2
46 | 1.79 | 117 | 0.408 | -0.095 | 0.121 | -5 | -3 | +2
SUMMARY: peak wrist speed 6.27 m/s at f30 (contact f42); path f34->f42: length 0.561 m, chord 0.325 m, straightness 0.58, max deviation from chord 20.0 cm; elbow at contact 121 deg

## 0459 ENG-20261231-BLR2-BL3-d17e-manny2-0459
strike clips: ['pexels_7780185_left_fighter_0076_punch', 'pexels_7780185_left_fighter_0076_punch']
hand layer at contact (fingertip distances): {"A": [{"strike": 0, "kind": "hit", "effector": "r_fist", "frame": 42, "fingertips_cm": {"index": 3.62, "middle": 3.51, "ring": 3.43, "pinky": 3.6, "thumb": 4.28}}], "B": [{"strike": 1, "kind": "hit", "effector": "r_fist", "frame": 42, "fingertips_cm": {"index": 4.78, "middle": 4.68, "ring": 4.52, "pinky": 3.83, "thumb": 4.42}}]}

### attacker A -> B, contact f42, touched HeadBase gap 0.0 cm (contact)
f | wrist speed m/s | elbow interior deg | wrist-to-target-head m | wrist height - shoulder height m | wrist lateral offset from shoulder->target line m | pelvis yaw deg | shoulder yaw deg | sep (shoulder-pelvis) deg
26 | 0.33 | 50 | 1.762 | -0.081 | 0.106 | -92 | -87 | +5
27 | 1.80 | 61 | 1.566 | -0.122 | 0.140 | -100 | -97 | +3
28 | 1.97 | 73 | 1.449 | -0.154 | 0.176 | -105 | -103 | +2
29 | 1.86 | 85 | 1.343 | -0.186 | 0.217 | -110 | -109 | +1
30 | 1.86 | 94 | 1.257 | -0.200 | 0.246 | -115 | -115 | +0
31 | 1.76 | 103 | 1.179 | -0.215 | 0.278 | -120 | -121 | -1
32 | 1.51 | 103 | 1.099 | -0.210 | 0.288 | -125 | -126 | -1
33 | 1.45 | 104 | 1.027 | -0.206 | 0.298 | -129 | -131 | -1
34 | 3.27 | 142 | 0.924 | -0.187 | 0.358 | -131 | -132 | -1
35 | 4.52 | 177 | 0.719 | -0.080 | 0.315 | -133 | -133 | +0
36 | 0.00 | 177 | 0.719 | -0.080 | 0.315 | -133 | -133 | +0
37 | 8.20 | 177 | 0.535 | +0.146 | 0.149 | -129 | -130 | -1
38 | 5.85 | 130 | 0.418 | -0.102 | 0.292 | -118 | -114 | +3
39 | 2.74 | 125 | 0.399 | -0.046 | 0.226 | -118 | -115 | +3
40 | 3.12 | 119 | 0.456 | +0.023 | 0.161 | -120 | -117 | +3
41 | 4.53 | 126 | 0.523 | -0.086 | 0.339 | -123 | -122 | +0
42 | 8.84 | 163 | 0.270 | +0.132 | 0.049 | -121 | -116 | +5
43 | 0.00 | 163 | 0.270 | +0.132 | 0.049 | -121 | -116 | +5
44 | 0.00 | 163 | 0.270 | +0.132 | 0.049 | -121 | -116 | +5
45 | 0.00 | 163 | 0.270 | +0.132 | 0.049 | -121 | -116 | +5
46 | 0.00 | 163 | 0.270 | +0.132 | 0.049 | -121 | -116 | +5
SUMMARY: peak wrist speed 8.84 m/s at f42 (contact f42); path f34->f42: length 1.575 m, chord 0.844 m, straightness 0.54, max deviation from chord 20.9 cm; elbow at contact 163 deg

### attacker B -> A, contact f42, touched RightLowerArm gap 0.42 cm (contact)
f | wrist speed m/s | elbow interior deg | wrist-to-target-head m | wrist height - shoulder height m | wrist lateral offset from shoulder->target line m | pelvis yaw deg | shoulder yaw deg | sep (shoulder-pelvis) deg
26 | 0.36 | 75 | 1.624 | -0.059 | 0.066 | 86 | 90 | +4
27 | 2.51 | 63 | 1.586 | -0.099 | 0.144 | 72 | 73 | +1
28 | 1.60 | 71 | 1.495 | -0.127 | 0.199 | 64 | 65 | +1
29 | 1.47 | 79 | 1.415 | -0.155 | 0.252 | 57 | 57 | -0
30 | 1.79 | 89 | 1.334 | -0.184 | 0.303 | 53 | 52 | -1
31 | 1.76 | 98 | 1.258 | -0.217 | 0.350 | 49 | 47 | -2
32 | 1.90 | 102 | 1.202 | -0.252 | 0.383 | 46 | 45 | -2
33 | 1.87 | 106 | 1.148 | -0.288 | 0.410 | 45 | 43 | -2
34 | 1.94 | 98 | 1.021 | -0.306 | 0.379 | 42 | 41 | -2
35 | 1.91 | 90 | 0.908 | -0.317 | 0.349 | 40 | 39 | -1
36 | 0.00 | 90 | 0.908 | -0.317 | 0.349 | 40 | 39 | -1
37 | 3.57 | 87 | 0.732 | -0.214 | 0.253 | 47 | 48 | +1
38 | 6.25 | 83 | 0.319 | -0.195 | 0.199 | 61 | 68 | +7
39 | 2.92 | 92 | 0.274 | -0.104 | 0.120 | 58 | 68 | +10
40 | 3.68 | 101 | 0.316 | +0.020 | 0.022 | 55 | 66 | +11
41 | 6.60 | 89 | 0.339 | -0.093 | 0.230 | 49 | 62 | +13
42 | 6.27 | 86 | 0.303 | -0.037 | 0.041 | 48 | 61 | +13
43 | 0.00 | 86 | 0.303 | -0.037 | 0.041 | 48 | 61 | +13
44 | 0.00 | 86 | 0.303 | -0.037 | 0.041 | 48 | 61 | +13
45 | 0.00 | 86 | 0.303 | -0.037 | 0.041 | 48 | 61 | +13
46 | 0.00 | 86 | 0.303 | -0.037 | 0.041 | 48 | 61 | +13
SUMMARY: peak wrist speed 6.60 m/s at f41 (contact f42); path f34->f42: length 1.300 m, chord 0.593 m, straightness 0.46, max deviation from chord 14.8 cm; elbow at contact 86 deg

## 0524 ENG-20261231-BLR2-BL2-d17e-hana-0524
strike clips: ['pexels_7780185_right_fighter_0036_punch']
hand layer at contact (fingertip distances): {"A": [{"strike": 0, "kind": "hit", "effector": "r_fist", "frame": 41, "fingertips_cm": {"index": 9.79, "middle": 10.55, "ring": 8.98, "pinky": 7.78, "thumb": 5.91}}], "B": null}

### attacker A -> B, contact f41, touched HeadBase gap 0.37 cm (contact)
f | wrist speed m/s | elbow interior deg | wrist-to-target-head m | wrist height - shoulder height m | wrist lateral offset from shoulder->target line m | pelvis yaw deg | shoulder yaw deg | sep (shoulder-pelvis) deg
25 | 0.78 | 49 | 1.764 | -0.086 | 0.083 | -90 | -85 | +4
26 | 1.94 | 53 | 1.684 | -0.080 | 0.087 | -86 | -82 | +4
27 | 1.90 | 56 | 1.607 | -0.071 | 0.094 | -81 | -78 | +3
28 | 3.64 | 64 | 1.461 | -0.049 | 0.117 | -74 | -71 | +3
29 | 3.41 | 71 | 1.330 | -0.021 | 0.151 | -66 | -64 | +2
30 | 6.09 | 79 | 1.103 | +0.049 | 0.229 | -49 | -47 | +2
31 | 2.40 | 77 | 1.009 | +0.049 | 0.239 | -41 | -40 | +2
32 | 2.34 | 75 | 0.916 | +0.051 | 0.245 | -33 | -32 | +1
33 | 1.92 | 77 | 0.849 | +0.013 | 0.259 | -24 | -23 | +1
34 | 1.76 | 81 | 0.790 | -0.028 | 0.270 | -16 | -14 | +2
35 | 0.51 | 74 | 0.769 | -0.037 | 0.252 | -9 | -7 | +2
36 | 0.65 | 67 | 0.747 | -0.045 | 0.228 | -2 | 1 | +3
37 | 0.00 | 67 | 0.747 | -0.045 | 0.228 | -2 | 1 | +3
38 | 1.35 | 80 | 0.641 | -0.038 | 0.267 | 1 | 3 | +3
39 | 1.80 | 93 | 0.540 | -0.024 | 0.286 | 3 | 6 | +2
40 | 4.40 | 130 | 0.464 | -0.112 | 0.278 | 4 | 6 | +2
41 | 6.15 | 117 | 0.266 | -0.211 | 0.030 | 2 | 4 | +2
42 | 0.00 | 117 | 0.266 | -0.211 | 0.030 | 2 | 4 | +2
43 | 0.00 | 117 | 0.266 | -0.211 | 0.030 | 2 | 4 | +2
44 | 0.00 | 117 | 0.266 | -0.211 | 0.030 | 2 | 4 | +2
45 | 2.55 | 124 | 0.266 | -0.167 | 0.012 | -3 | -1 | +2
SUMMARY: peak wrist speed 6.15 m/s at f41 (contact f41); path f33->f41: length 0.692 m, chord 0.536 m, straightness 0.77, max deviation from chord 16.4 cm; elbow at contact 117 deg

## 0536 ENG-20261231-BLR2-BL3-d17e-hana-0536
strike clips: ['pexels_7780185_left_fighter_0076_punch', 'pexels_7780185_left_fighter_0076_punch']
hand layer at contact (fingertip distances): {"A": [{"strike": 0, "kind": "hit", "effector": "r_fist", "frame": 41, "fingertips_cm": {"index": 9.79, "middle": 10.55, "ring": 8.98, "pinky": 7.78, "thumb": 5.91}}], "B": [{"strike": 1, "kind": "hit", "effector": "r_fist", "frame": 41, "fingertips_cm": {"index": 8.22, "middle": 8.86, "ring": 7.53, "pinky": 6.53, "thumb": 5.12}}]}

### attacker A -> B, contact f41, touched HeadBase gap 16.97 cm (miss)
f | wrist speed m/s | elbow interior deg | wrist-to-target-head m | wrist height - shoulder height m | wrist lateral offset from shoulder->target line m | pelvis yaw deg | shoulder yaw deg | sep (shoulder-pelvis) deg
25 | 0.17 | 50 | 1.903 | -0.074 | 0.071 | -92 | -86 | +5
26 | 0.20 | 50 | 1.898 | -0.082 | 0.078 | -92 | -87 | +5
27 | 1.39 | 61 | 1.778 | -0.126 | 0.106 | -99 | -96 | +3
28 | 1.94 | 73 | 1.655 | -0.154 | 0.129 | -103 | -101 | +3
29 | 1.87 | 85 | 1.539 | -0.183 | 0.159 | -107 | -105 | +2
30 | 2.28 | 94 | 1.392 | -0.189 | 0.170 | -111 | -109 | +1
31 | 2.17 | 103 | 1.250 | -0.193 | 0.185 | -114 | -114 | +0
32 | 2.27 | 103 | 1.078 | -0.174 | 0.174 | -116 | -116 | -1
33 | 2.23 | 104 | 0.910 | -0.154 | 0.168 | -117 | -119 | -1
34 | 1.08 | 94 | 0.775 | -0.157 | 0.131 | -116 | -119 | -3
35 | 0.71 | 83 | 0.653 | -0.187 | 0.151 | -114 | -117 | -3
36 | 1.03 | 76 | 0.562 | -0.187 | 0.147 | -108 | -111 | -3
37 | 3.36 | 63 | 0.373 | -0.165 | 0.107 | -93 | -96 | -3
38 | 2.15 | 57 | 0.323 | -0.138 | 0.072 | -84 | -87 | -3
39 | 1.46 | 58 | 0.350 | -0.094 | 0.023 | -77 | -80 | -3
40 | 1.43 | 60 | 0.419 | -0.041 | 0.056 | -71 | -69 | +2
41 | 0.00 | 60 | 0.419 | -0.041 | 0.056 | -71 | -69 | +2
42 | 0.00 | 60 | 0.419 | -0.041 | 0.056 | -71 | -69 | +2
43 | 0.00 | 60 | 0.419 | -0.041 | 0.056 | -71 | -69 | +2
44 | 0.00 | 60 | 0.419 | -0.041 | 0.056 | -71 | -69 | +2
45 | 0.00 | 60 | 0.419 | -0.041 | 0.056 | -71 | -69 | +2
SUMMARY: peak wrist speed 3.36 m/s at f37 (contact f41); path f33->f41: length 0.468 m, chord 0.365 m, straightness 0.78, max deviation from chord 6.9 cm; elbow at contact 60 deg

### attacker B -> A, contact f41, touched LeftHand gap 28.14 cm (miss)
f | wrist speed m/s | elbow interior deg | wrist-to-target-head m | wrist height - shoulder height m | wrist lateral offset from shoulder->target line m | pelvis yaw deg | shoulder yaw deg | sep (shoulder-pelvis) deg
25 | 0.21 | 56 | 1.989 | -0.089 | 0.136 | 88 | 92 | +5
26 | 0.21 | 57 | 1.984 | -0.093 | 0.137 | 87 | 90 | +4
27 | 1.61 | 50 | 1.924 | -0.102 | 0.126 | 72 | 74 | +2
28 | 2.01 | 63 | 1.805 | -0.120 | 0.152 | 66 | 67 | +1
29 | 1.86 | 76 | 1.697 | -0.138 | 0.184 | 60 | 61 | +0
30 | 1.95 | 85 | 1.567 | -0.154 | 0.211 | 58 | 57 | -0
31 | 1.84 | 94 | 1.443 | -0.171 | 0.238 | 56 | 54 | -1
32 | 2.17 | 98 | 1.302 | -0.183 | 0.254 | 56 | 54 | -2
33 | 2.17 | 101 | 1.167 | -0.197 | 0.270 | 56 | 55 | -2
34 | 2.63 | 100 | 1.040 | -0.188 | 0.267 | 58 | 56 | -2
35 | 2.73 | 98 | 0.892 | -0.183 | 0.268 | 60 | 58 | -2
36 | 3.28 | 100 | 0.771 | -0.163 | 0.265 | 68 | 66 | -2
37 | 5.14 | 116 | 0.613 | -0.110 | 0.300 | 85 | 88 | +3
38 | 3.51 | 131 | 0.559 | +0.001 | 0.315 | 94 | 99 | +5
39 | 3.61 | 141 | 0.523 | +0.147 | 0.287 | 99 | 105 | +6
40 | 4.00 | 151 | 0.522 | +0.278 | 0.258 | 103 | 115 | +12
41 | 0.00 | 151 | 0.522 | +0.278 | 0.258 | 103 | 115 | +12
42 | 0.00 | 151 | 0.522 | +0.278 | 0.258 | 103 | 115 | +12
43 | 0.00 | 151 | 0.522 | +0.278 | 0.258 | 103 | 115 | +12
44 | 0.00 | 151 | 0.522 | +0.278 | 0.258 | 103 | 115 | +12
45 | 0.00 | 151 | 0.522 | +0.278 | 0.258 | 103 | 115 | +12
SUMMARY: peak wrist speed 5.14 m/s at f37 (contact f41); path f33->f41: length 1.037 m, chord 0.778 m, straightness 0.75, max deviation from chord 28.7 cm; elbow at contact 151 deg
## Appendix (added for Neco's slow-mo comments): body travel and height, from joints_full
Forward = toward the partner's pelvis at f26; lateral = left of that line; metres.
### 0438 Dark (A): f | pelvis fwd | pelvis lateral | pelvis z | L_wrist z − L_shoulder z | L_wrist fwd of chest | R_ankle fwd | L_ankle fwd | L_ankle lat | R_ankle lat
26 0.000 0.000 1.019 −0.093 0.127 −0.085 0.037 −0.018 −0.034
30 0.594 −0.002 0.973 −0.093 0.048 0.446 0.605 −0.052 −0.137
34 1.039 −0.035 0.991 −0.073 −0.051 0.971 1.075 −0.077 −0.242
36 1.044 −0.064 1.011 −0.077 −0.091 1.049 1.060 0.044 −0.247
38 1.026 −0.087 1.021 −0.095 −0.121 1.013 1.023 0.087 −0.224
40 0.866 −0.163 1.020 −0.210 −0.231 0.776 0.848 0.153 −0.225
42 (contact) 0.784 −0.185 0.988 −0.348 −0.261 0.665 0.791 0.182 −0.250
46 0.789 −0.183 0.980 −0.321 −0.250 0.740 0.715 0.096 −0.327
48 0.821 −0.177 0.976 −0.273 −0.248 0.849 0.635 0.023 −0.428
### 2319 (both): f | A pelvis z | A head z | A pelvis fwd | B pelvis z | B head z | B pelvis fwd | pelvis gap
26 1.013 1.496 0.000 1.017 1.502 0.000 1.882
30 0.909 1.392 0.195 0.909 1.392 0.194 1.493
32 0.803 1.286 0.378 0.812 1.296 0.350 1.154
34 0.816 1.297 0.491 0.824 1.308 0.368 1.023
36 0.888 1.329 0.570 0.887 1.354 0.348 0.964
38 0.967 1.407 0.730 0.963 1.444 0.348 0.807
40 0.990 1.400 0.771 0.984 1.464 0.343 0.790
41-44 (contact + hold) 0.979 1.395 0.652 0.973 1.454 0.329 0.913
46 0.966 1.431 0.695 0.969 1.453 0.275 0.923
48 0.968 1.453 0.558 0.973 1.456 0.283 1.043
