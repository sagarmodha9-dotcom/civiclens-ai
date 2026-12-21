# Reconciliation against USAspending — 2026-12-21T19:44:07+00:00

R1 completeness: 30 cells re-counted now, 30 exact, 0 with a delta, 0 beyond the 0.5% tolerance. R2 window sums: 50 sampled awards, 0 mismatches. R3 agency-year vs spending_over_time: 30 available, 0 with a non-zero delta, 0 beyond tolerance, 0 dollar differences on cells whose row count was exact. **PASS** (R2 must be exact to the cent; R1 and R3 deltas must stay within 0.5%; a cell with an exact row count must also match in dollars exactly; R3 grain: spending_over_time, spending_level=transactions, group=month, summed over the FY window (confirmed 2026-10-24)).

| check | agency | FY | ours | API | delta / match |
|---|---|---|---|---|---|
| R1 count | 013 | 2022 | 3,905 | 3905 | 0 |
| R1 count | 013 | 2023 | 3,469 | 3469 | 0 |
| R1 count | 013 | 2024 | 2,924 | 2924 | 0 |
| R1 count | 013 | 2025 | 2,653 | 2653 | 0 |
| R1 count | 013 | 2026 | 2,156 | 2156 | 0 |
| R1 count | 020 | 2022 | 3,821 | 3821 | 0 |
| R1 count | 020 | 2023 | 3,308 | 3308 | 0 |
| R1 count | 020 | 2024 | 3,372 | 3372 | 0 |
| R1 count | 020 | 2025 | 4,017 | 4017 | 0 |
| R1 count | 020 | 2026 | 2,882 | 2882 | 0 |
| R1 count | 028 | 2022 | 438 | 438 | 0 |
| R1 count | 028 | 2023 | 378 | 378 | 0 |
| R1 count | 028 | 2024 | 369 | 369 | 0 |
| R1 count | 028 | 2025 | 313 | 313 | 0 |
| R1 count | 028 | 2026 | 235 | 235 | 0 |
| R1 count | 036 | 2022 | 5,197 | 5197 | 0 |
| R1 count | 036 | 2023 | 4,259 | 4259 | 0 |
| R1 count | 036 | 2024 | 3,956 | 3956 | 0 |
| R1 count | 036 | 2025 | 3,905 | 3905 | 0 |
| R1 count | 036 | 2026 | 4,359 | 4359 | 0 |
| R1 count | 070 | 2022 | 8,020 | 8020 | 0 |
| R1 count | 070 | 2023 | 6,654 | 6654 | 0 |
| R1 count | 070 | 2024 | 5,502 | 5502 | 0 |
| R1 count | 070 | 2025 | 5,043 | 5043 | 0 |
| R1 count | 070 | 2026 | 4,457 | 4457 | 0 |
| R1 count | 075 | 2022 | 5,938 | 5938 | 0 |
| R1 count | 075 | 2023 | 5,453 | 5453 | 0 |
| R1 count | 075 | 2024 | 4,837 | 4837 | 0 |
| R1 count | 075 | 2025 | 4,305 | 4305 | 0 |
| R1 count | 075 | 2026 | 3,746 | 3746 | 0 |
| R2 award `CONT_AWD_36C24726F0009_3600_GS35F389DA_4732` | 036 | 2026 | 1 tx, $78,054.70 | 1 tx, $78,054.70 (lifetime $161914.87) | match |
| R2 award `CONT_AWD_28321321FDX030089_2800_NNG15SC98B_8000` | 028 | 2026 | 1 tx, $350,537.50 | 1 tx, $350,537.50 (lifetime $3743409.3) | match |
| R2 award `CONT_AWD_70B06C24F00000502_7014_70RTAC21D00000001_7001` | 070 | 2026 | 1 tx, $0.00 | 1 tx, $0.00 (lifetime $958722.51) | match |
| R2 award `CONT_AWD_HSCETE11J00164_7012_HSHQDC07D00029_7001` | 070 | 2023 | 1 tx, $0.00 | 1 tx, $0.00 (lifetime $5988.3) | match |
| R2 award `CONT_AWD_70CTD018FC0000056_7012_HSHQDC11A00043_7001` | 070 | 2023 | 1 tx, $0.00 | 1 tx, $0.00 (lifetime $338022.0) | match |
| R2 award `CONT_AWD_36C26022P1052_3600_-NONE-_-NONE-` | 036 | 2022 | 1 tx, $35,158.00 | 1 tx, $35,158.00 (lifetime $33571.6) | match |
| R2 award `CONT_AWD_36C10B21C0024_3600_-NONE-_-NONE-` | 036 | 2022 | 1 tx, $584,384.00 | 1 tx, $584,384.00 (lifetime $1765856.0) | match |
| R2 award `CONT_AWD_36C24225P1380_3600_-NONE-_-NONE-` | 036 | 2025 | 1 tx, $283,250.00 | 1 tx, $283,250.00 (lifetime $0.0) | match |
| R2 award `CONT_AWD_75N90020P00477_7529_-NONE-_-NONE-` | 075 | 2022 | 1 tx, $8,000.00 | 1 tx, $8,000.00 (lifetime $198000.0) | match |
| R2 award `CONT_AWD_1331L522F13230058_1323_DOCSS130117BU0003_1301` | 013 | 2022 | 1 tx, $1,108,574.41 | 1 tx, $1,108,574.41 (lifetime $1108574.41) | match |
| R2 award `CONT_AWD_2031JW26F00074_2046_NNG15SC71B_8000` | 020 | 2026 | 1 tx, $106,744.11 | 1 tx, $106,744.11 (lifetime $106744.11) | match |
| R2 award `CONT_AWD_75ACF123F80037_7590_47QTCA19D00F2_4732` | 075 | 2026 | 7 tx, $10,842,666.42 | 7 tx, $10,842,666.42 (lifetime $22302026.36) | match |
| R2 award `CONT_AWD_HSSCCG11J00163_7003_HSHQDC06D00021_7001` | 070 | 2026 | 1 tx, $-2,050,204.43 | 1 tx, $-2,050,204.43 (lifetime $329952976.21) | match |
| R2 award `CONT_AWD_75H70420F80004_7527_GS35F0119P_4730` | 075 | 2022 | 3 tx, $427,611.95 | 3 tx, $427,611.95 (lifetime $1838366.23) | match |
| R2 award `CONT_AWD_2032H520F00822_2050_2032H518A00009_2050` | 020 | 2023 | 2 tx, $1,354,309.97 | 2 tx, $1,354,309.97 (lifetime $9386244.05) | match |
| R2 award `CONT_AWD_75R60223F34006_7526_75R60222A00033_7526` | 075 | 2023 | 1 tx, $1,007,356.90 | 1 tx, $1,007,356.90 (lifetime $1007356.9) | match |
| R2 award `CONT_AWD_75N94B24F00004_7529_GS07F147DA_4732` | 075 | 2025 | 1 tx, $0.00 | 1 tx, $0.00 (lifetime $97312.0) | match |
| R2 award `CONT_AWD_1332KP22FNEEO0020_1330_1332KP22DNEEO0001_1330` | 013 | 2024 | 2 tx, $158,570.16 | 2 tx, $158,570.16 (lifetime $793543.32) | match |
| R2 award `CONT_AWD_2023H219P00274_2050_-NONE-_-NONE-` | 020 | 2023 | 1 tx, $-30.00 | 1 tx, $-30.00 (lifetime $3150.0) | match |
| R2 award `CONT_AWD_70FA4023F00000352_7022_HSHQDC13D00020_7001` | 070 | 2023 | 1 tx, $10,208.49 | 1 tx, $10,208.49 (lifetime $10208.49) | match |
| R2 award `CONT_AWD_1305M423CNAAA0032_1330_-NONE-_-NONE-` | 013 | 2023 | 1 tx, $16,071.61 | 1 tx, $16,071.61 (lifetime $16071.61) | match |
| R2 award `CONT_AWD_2032H524C00060_2050_-NONE-_-NONE-` | 020 | 2025 | 3 tx, $716,570.40 | 3 tx, $716,570.40 (lifetime $2135660.76) | match |
| R2 award `CONT_AWD_70FB8020F00000099_7022_70FB8019A00000008_7022` | 070 | 2025 | 1 tx, $-2,300.00 | 1 tx, $-2,300.00 (lifetime $28400.0) | match |
| R2 award `CONT_AWD_70RTAC18FR0000181_7001_47QTCA18D001C_4732` | 070 | 2023 | 1 tx, $0.00 | 1 tx, $0.00 (lifetime $372874.92) | match |
| R2 award `CONT_AWD_1333ND20PNB480368_1341_-NONE-_-NONE-` | 013 | 2024 | 1 tx, $151,942.00 | 1 tx, $151,942.00 (lifetime $730494.0) | match |
| R2 award `CONT_AWD_75F40121F19005_7524_HHSF223201700019B_7524` | 075 | 2022 | 4 tx, $25,393,606.79 | 4 tx, $25,393,606.79 (lifetime $86143930.04) | match |
| R2 award `CONT_AWD_HSTS0216JOIA132_7013_HSHQDC13D00025_7001` | 070 | 2024 | 1 tx, $0.00 | 1 tx, $0.00 (lifetime $638400.0) | match |
| R2 award `CONT_AWD_2031ZB20F00003_2041_NNG15SC65B_8000` | 020 | 2023 | 1 tx, $5,980.13 | 1 tx, $5,980.13 (lifetime $29900.65) | match |
| R2 award `CONT_AWD_70CTD020FR0000228_7012_HSHQDC12D00011_7001` | 070 | 2022 | 1 tx, $0.00 | 1 tx, $0.00 (lifetime $7875.0) | match |
| R2 award `CONT_AWD_20343020F00034_2036_20343018A00004_2036` | 020 | 2022 | 1 tx, $855,244.80 | 1 tx, $855,244.80 (lifetime $1993558.48) | match |
| R2 award `CONT_AWD_1305M426F0119_1330_DOCST133018CQ0073_1330` | 013 | 2026 | 1 tx, $2,985,214.82 | 1 tx, $2,985,214.82 (lifetime $2985214.82) | match |
| R2 award `CONT_AWD_DOC40PAPT1611109_1344_GS35F0256K_4730` | 013 | 2024 | 1 tx, $-135.00 | 1 tx, $-135.00 (lifetime $167276.25) | match |
| R2 award `CONT_AWD_36C24620N0431_3600_NNG15SD90B_8000` | 036 | 2023 | 1 tx, $12,678.39 | 1 tx, $12,678.39 (lifetime $38035.17) | match |
| R2 award `CONT_AWD_20341119F00054_2036_GS35F537GA_4732` | 020 | 2022 | 2 tx, $286,069.05 | 2 tx, $286,069.05 (lifetime $689806.21) | match |
| R2 award `CONT_AWD_28321325FDX030069_2800_NNG15SD56B_8000` | 028 | 2026 | 1 tx, $23,606.38 | 1 tx, $23,606.38 (lifetime $47212.76) | match |
| R2 award `CONT_AWD_70US0922F2GSA0003_7009_47QTCA20D00B5_4732` | 070 | 2025 | 4 tx, $5,552,027.00 | 4 tx, $5,552,027.00 (lifetime $20321694.0) | match |
| R2 award `CONT_AWD_36C10B26F0151_3600_NNG15SD38B_8000` | 036 | 2026 | 1 tx, $192,850.00 | 1 tx, $192,850.00 (lifetime $192850.0) | match |
| R2 award `CONT_AWD_75D30124P18975_7523_-NONE-_-NONE-` | 075 | 2024 | 1 tx, $39,410.00 | 1 tx, $39,410.00 (lifetime $118630.87) | match |
| R2 award `CONT_AWD_36C24420P0548_3600_-NONE-_-NONE-` | 036 | 2022 | 2 tx, $30,450.00 | 2 tx, $30,450.00 (lifetime $163873.0) | match |
| R2 award `CONT_AWD_28321323FA0010032_2800_28321321A00040025_2800` | 028 | 2023 | 1 tx, $59,265.00 | 1 tx, $59,265.00 (lifetime $59265.0) | match |
| R2 award `CONT_AWD_75A50223F80020_7505_47QSWA18D008F_4732` | 075 | 2023 | 1 tx, $199,999.72 | 1 tx, $199,999.72 (lifetime $410174.06) | match |
| R2 award `CONT_AWD_75H70726P00085_7527_-NONE-_-NONE-` | 075 | 2026 | 1 tx, $6,055.37 | 1 tx, $6,055.37 (lifetime $6055.37) | match |
| R2 award `CONT_AWD_75H70721P00090_7527_-NONE-_-NONE-` | 075 | 2024 | 2 tx, $-6,434.31 | 2 tx, $-6,434.31 (lifetime $9165.69) | match |
| R2 award `CONT_AWD_70B04C24F00001129_7014_47QTCK18D0009_4732` | 070 | 2026 | 10 tx, $259,814,302.32 | 10 tx, $259,814,302.32 (lifetime $718063844.4) | match |
| R2 award `CONT_AWD_1331L522P13210085_1301_-NONE-_-NONE-` | 013 | 2026 | 1 tx, $19,274.04 | 1 tx, $19,274.04 (lifetime $91979.64) | match |
| R2 award `CONT_AWD_70RCSJ24FC0000006_7001_70RTAC19A00000009_7001` | 070 | 2025 | 2 tx, $-267,772.81 | 2 tx, $-267,772.81 (lifetime $3732227.04) | match |
| R2 award `CONT_AWD_1333ND24PNB730489_1341_-NONE-_-NONE-` | 013 | 2024 | 2 tx, $41,167.00 | 2 tx, $41,167.00 (lifetime $41167.0) | match |
| R2 award `CONT_AWD_2031JW25F00045_2046_NNG15SC82B_8000` | 020 | 2025 | 1 tx, $49,146.95 | 1 tx, $49,146.95 (lifetime $100846.87) | match |
| R2 award `CONT_AWD_75H71222P00189_7527_-NONE-_-NONE-` | 075 | 2023 | 1 tx, $2,700.00 | 1 tx, $2,700.00 (lifetime $11500.0) | match |
| R2 award `CONT_AWD_1333ND25PNB600035_1341_-NONE-_-NONE-` | 013 | 2025 | 1 tx, $173,270.00 | 1 tx, $173,270.00 (lifetime $347615.0) | match |
| R3 agency-year | 013 | 2022 | $1,173,544,861.68 | $1,173,544,861.68 | 0.00 |
| R3 agency-year | 013 | 2023 | $1,315,663,689.24 | $1,315,663,689.24 | 0.00 |
| R3 agency-year | 013 | 2024 | $1,383,383,403.07 | $1,383,383,403.07 | 0.00 |
| R3 agency-year | 013 | 2025 | $1,359,223,240.59 | $1,359,223,240.59 | 0.00 |
| R3 agency-year | 013 | 2026 | $1,642,984,269.46 | $1,642,984,269.46 | 0.00 |
| R3 agency-year | 020 | 2022 | $1,819,975,487.12 | $1,819,975,487.12 | 0.00 |
| R3 agency-year | 020 | 2023 | $2,243,192,310.47 | $2,243,192,310.47 | 0.00 |
| R3 agency-year | 020 | 2024 | $2,675,734,665.92 | $2,675,734,665.92 | 0.00 |
| R3 agency-year | 020 | 2025 | $3,180,881,634.19 | $3,180,881,634.19 | 0.00 |
| R3 agency-year | 020 | 2026 | $2,301,672,105.99 | $2,301,672,105.99 | 0.00 |
| R3 agency-year | 028 | 2022 | $1,004,831,340.74 | $1,004,831,340.74 | 0.00 |
| R3 agency-year | 028 | 2023 | $1,052,732,490.79 | $1,052,732,490.79 | 0.00 |
| R3 agency-year | 028 | 2024 | $938,381,084.59 | $938,381,084.59 | 0.00 |
| R3 agency-year | 028 | 2025 | $781,780,087.36 | $781,780,087.36 | 0.00 |
| R3 agency-year | 028 | 2026 | $1,057,911,411.10 | $1,057,911,411.10 | 0.00 |
| R3 agency-year | 036 | 2022 | $6,730,049,177.47 | $6,730,049,177.47 | 0.00 |
| R3 agency-year | 036 | 2023 | $6,198,112,859.95 | $6,198,112,859.95 | 0.00 |
| R3 agency-year | 036 | 2024 | $6,872,372,181.29 | $6,872,372,181.29 | 0.00 |
| R3 agency-year | 036 | 2025 | $7,218,988,780.63 | $7,218,988,780.63 | 0.00 |
| R3 agency-year | 036 | 2026 | $8,595,695,086.78 | $8,595,695,086.78 | 0.00 |
| R3 agency-year | 070 | 2022 | $3,783,804,771.57 | $3,783,804,771.57 | 0.00 |
| R3 agency-year | 070 | 2023 | $4,146,356,227.22 | $4,146,356,227.22 | 0.00 |
| R3 agency-year | 070 | 2024 | $4,582,246,262.80 | $4,582,246,262.80 | 0.00 |
| R3 agency-year | 070 | 2025 | $4,596,020,513.99 | $4,596,020,513.99 | 0.00 |
| R3 agency-year | 070 | 2026 | $5,815,458,933.35 | $5,815,458,933.35 | 0.00 |
| R3 agency-year | 075 | 2022 | $5,509,647,177.25 | $5,509,647,177.25 | 0.00 |
| R3 agency-year | 075 | 2023 | $5,442,460,725.89 | $5,442,460,725.89 | 0.00 |
| R3 agency-year | 075 | 2024 | $5,503,105,625.86 | $5,503,105,625.86 | 0.00 |
| R3 agency-year | 075 | 2025 | $5,190,895,809.15 | $5,190,895,809.15 | 0.00 |
| R3 agency-year | 075 | 2026 | $5,697,245,887.39 | $5,697,245,887.39 | 0.00 |
