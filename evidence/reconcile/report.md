# Reconciliation against USAspending — 2026-11-30T23:33:02+00:00

R1 completeness: 30 cells re-counted now, 26 exact, 4 with a delta, 0 beyond the 0.5% tolerance. R2 window sums: 50 sampled awards, 0 mismatches. R3 agency-year vs spending_over_time: 30 available, 4 with a non-zero delta, 0 beyond tolerance, 0 dollar differences on cells whose row count was exact. **PASS** (R2 must be exact to the cent; R1 and R3 deltas must stay within 0.5%; a cell with an exact row count must also match in dollars exactly; R3 grain: spending_over_time, spending_level=transactions, group=month, summed over the FY window (confirmed 2026-10-24)).

| check | agency | FY | ours | API | delta / match |
|---|---|---|---|---|---|
| R1 count | 013 | 2022 | 3,905 | 3905 | 0 |
| R1 count | 013 | 2023 | 3,469 | 3469 | 0 |
| R1 count | 013 | 2024 | 2,925 | 2925 | 0 |
| R1 count | 013 | 2025 | 2,653 | 2653 | 0 |
| R1 count | 013 | 2026 | 2,155 | 2155 | 0 |
| R1 count | 020 | 2022 | 3,822 | 3822 | 0 |
| R1 count | 020 | 2023 | 3,308 | 3309 | -1 |
| R1 count | 020 | 2024 | 3,372 | 3375 | -3 |
| R1 count | 020 | 2025 | 4,020 | 4022 | -2 |
| R1 count | 020 | 2026 | 2,869 | 2876 | -7 |
| R1 count | 028 | 2022 | 438 | 438 | 0 |
| R1 count | 028 | 2023 | 378 | 378 | 0 |
| R1 count | 028 | 2024 | 369 | 369 | 0 |
| R1 count | 028 | 2025 | 313 | 313 | 0 |
| R1 count | 028 | 2026 | 235 | 235 | 0 |
| R1 count | 036 | 2022 | 5,197 | 5197 | 0 |
| R1 count | 036 | 2023 | 4,260 | 4260 | 0 |
| R1 count | 036 | 2024 | 3,961 | 3961 | 0 |
| R1 count | 036 | 2025 | 3,912 | 3912 | 0 |
| R1 count | 036 | 2026 | 4,370 | 4370 | 0 |
| R1 count | 070 | 2022 | 8,020 | 8020 | 0 |
| R1 count | 070 | 2023 | 6,654 | 6654 | 0 |
| R1 count | 070 | 2024 | 5,502 | 5502 | 0 |
| R1 count | 070 | 2025 | 5,043 | 5043 | 0 |
| R1 count | 070 | 2026 | 4,459 | 4459 | 0 |
| R1 count | 075 | 2022 | 5,944 | 5944 | 0 |
| R1 count | 075 | 2023 | 5,465 | 5465 | 0 |
| R1 count | 075 | 2024 | 4,842 | 4842 | 0 |
| R1 count | 075 | 2025 | 4,311 | 4311 | 0 |
| R1 count | 075 | 2026 | 3,745 | 3745 | 0 |
| R2 award `CONT_AWD_1331L522P13250095_1301_-NONE-_-NONE-` | 013 | 2022 | 1 tx, $4,565.00 | 1 tx, $4,565.00 (lifetime $4565.0) | match |
| R2 award `CONT_AWD_75F40125F19004_7524_75F40123D00018_7524` | 075 | 2025 | 1 tx, $1,499,958.00 | 1 tx, $1,499,958.00 (lifetime $1499958.0) | match |
| R2 award `CONT_AWD_HHSM500201700025G_7530_GS35F0256K_4730` | 075 | 2023 | 1 tx, $-0.33 | 1 tx, $-0.33 (lifetime $48245868.19) | match |
| R2 award `CONT_AWD_HSCETE11J00354_7012_HSHQDC07D00025_7001` | 070 | 2022 | 1 tx, $0.00 | 1 tx, $0.00 (lifetime $55054.49) | match |
| R2 award `CONT_AWD_1331L523FNWWG0378_1301_1331L519A13ES0041_1301` | 013 | 2023 | 1 tx, $26,841.14 | 1 tx, $26,841.14 (lifetime $26841.14) | match |
| R2 award `CONT_AWD_75P00118F00213_7570_NNG15SC82B_8000` | 075 | 2024 | 1 tx, $0.00 | 1 tx, $0.00 (lifetime $646403.18) | match |
| R2 award `CONT_AWD_1331L519FNCNJ0416_1301_DOCSA130114BU0006_1301` | 013 | 2024 | 1 tx, $844.94 | 1 tx, $844.94 (lifetime $130844.94) | match |
| R2 award `CONT_AWD_HSSCCG14J00005_7003_HSHQDC12D00010_7001` | 070 | 2025 | 1 tx, $0.00 | 1 tx, $0.00 (lifetime $8548843.06) | match |
| R2 award `CONT_AWD_36C10B25F0243_3600_NNG15SD21B_8000` | 036 | 2025 | 1 tx, $429,692.74 | 1 tx, $429,692.74 (lifetime $1110791.17) | match |
| R2 award `CONT_AWD_HHSN26900014_7529_HHSN269201300004I_7529` | 075 | 2023 | 1 tx, $-47,707.63 | 1 tx, $-47,707.63 (lifetime $765038.71) | match |
| R2 award `CONT_AWD_HSCEMD17P00121_7012_-NONE-_-NONE-` | 070 | 2022 | 1 tx, $-2,681.61 | 1 tx, $-2,681.61 (lifetime $156038.35) | match |
| R2 award `CONT_AWD_36C25926F0366_3600_NNG15SD34B_8000` | 036 | 2026 | 1 tx, $19,808.18 | 1 tx, $19,808.18 (lifetime $19808.18) | match |
| R2 award `CONT_AWD_HSTS0311JCIO556_7013_HSTS0311DCIO556_7013` | 070 | 2022 | 1 tx, $-1,473,906.28 | 1 tx, $-1,473,906.28 (lifetime $36188494.11) | match |
| R2 award `CONT_AWD_36C26020F0140_3600_NNG15SD22B_8000` | 036 | 2023 | 1 tx, $324,102.60 | 1 tx, $324,102.60 (lifetime $1463600.93) | match |
| R2 award `CONT_AWD_75H71019P01326_7527_-NONE-_-NONE-` | 075 | 2022 | 1 tx, $59,692.84 | 1 tx, $59,692.84 (lifetime $77582.67) | match |
| R2 award `CONT_AWD_75FCMC21F0099_7530_47QTCB21D0284_4732` | 075 | 2022 | 1 tx, $0.00 | 1 tx, $0.00 (lifetime $4499833.26) | match |
| R2 award `CONT_AWD_70T03024C7667N003_7013_-NONE-_-NONE-` | 070 | 2026 | 1 tx, $0.00 | 1 tx, $0.00 (lifetime $221991.0) | match |
| R2 award `CONT_AWD_HHSD2002016F92444_7523_HHSN316201500009W_7529` | 075 | 2022 | 1 tx, $0.00 | 1 tx, $0.00 (lifetime $591008.67) | match |
| R2 award `CONT_AWD_36C24123N0177_3600_36C24118G0043_3600` | 036 | 2023 | 1 tx, $54,438.00 | 1 tx, $54,438.00 (lifetime $54438.0) | match |
| R2 award `CONT_AWD_36C24720F0276_3600_GS35F0037M_4730` | 036 | 2022 | 1 tx, $38,570.78 | 1 tx, $38,570.78 (lifetime $191299.82) | match |
| R2 award `CONT_AWD_36C10A21F0107_3600_GS00T07NSD0007_4735` | 036 | 2023 | 1 tx, $0.00 | 1 tx, $0.00 (lifetime $8330951.58) | match |
| R2 award `CONT_AWD_70FA3020F00000645_7022_GS00Q17GWD2030_4732` | 070 | 2022 | 1 tx, $98,518.85 | 1 tx, $98,518.85 (lifetime $2053366.97) | match |
| R2 award `CONT_AWD_1333MF23FNFFK0030_1330_47QTCA22D0070_4732` | 013 | 2024 | 1 tx, $5,493.59 | 1 tx, $5,493.59 (lifetime $16493.83) | match |
| R2 award `CONT_AWD_75N97018F00088_7529_GS35F0119P_4730` | 075 | 2022 | 1 tx, $-647.28 | 1 tx, $-647.28 (lifetime $3331.32) | match |
| R2 award `CONT_AWD_1333BJ20F00280045_1344_DOC50PAPT1400015_1344` | 013 | 2026 | 1 tx, $-26,414.93 | 1 tx, $-26,414.93 (lifetime $1475713.32) | match |
| R2 award `CONT_AWD_2032H520F00172_2050_47QTCA19D00MV_4732` | 020 | 2023 | 1 tx, $124,198.92 | 1 tx, $124,198.92 (lifetime $873072.37) | match |
| R2 award `CONT_AWD_70FBR919F00000129_7022_70FA3018D00000002_7022` | 070 | 2024 | 1 tx, $-77.54 | 1 tx, $-77.54 (lifetime $185.2) | match |
| R2 award `CONT_AWD_1331L525F0311_1301_1331L522A13ES0001_1301` | 013 | 2025 | 1 tx, $20,159.00 | 1 tx, $20,159.00 (lifetime $20159.0) | match |
| R2 award `CONT_AWD_HHSD2002016F88640_7523_NNG15SD72B_8000` | 075 | 2022 | 1 tx, $0.00 | 1 tx, $0.00 (lifetime $481268.28) | match |
| R2 award `CONT_AWD_TIRNO11D000240009_2050_TIRNO11D00024_2050` | 020 | 2024 | 1 tx, $-33,489.07 | 1 tx, $-33,489.07 (lifetime $80382264.57) | match |
| R2 award `CONT_AWD_36C24825P1537_3600_-NONE-_-NONE-` | 036 | 2025 | 1 tx, $82,500.00 | 1 tx, $82,500.00 (lifetime $82500.0) | match |
| R2 award `CONT_AWD_2043FY20P00018_2050_-NONE-_-NONE-` | 020 | 2024 | 1 tx, $-11,244.01 | 1 tx, $-11,244.01 (lifetime $0.0) | match |
| R2 award `CONT_AWD_75P00123F80163_7570_GS35F0267X_4732` | 075 | 2024 | 1 tx, $99,138.16 | 1 tx, $99,138.16 (lifetime $192304.97) | match |
| R2 award `CONT_AWD_70RCSJ24FR0000053_7001_47QTCB22D0276_4732` | 070 | 2026 | 2 tx, $0.00 | 2 tx, $0.00 (lifetime $510322.73) | match |
| R2 award `CONT_AWD_2023H223P00418_2050_-NONE-_-NONE-` | 020 | 2025 | 1 tx, $-0.01 | 1 tx, $-0.01 (lifetime $105026.59) | match |
| R2 award `CONT_AWD_2032H523F00076_2050_TIRNO13D00001_2050` | 020 | 2023 | 2 tx, $3,714,692.32 | 2 tx, $3,714,692.32 (lifetime $3714692.32) | match |
| R2 award `CONT_AWD_36C10A21F0149_3600_NNG15SD34B_8000` | 036 | 2022 | 1 tx, $119,501.60 | 1 tx, $119,501.60 (lifetime $673201.6) | match |
| R2 award `CONT_AWD_36C10B22F0031_3600_NNG15SD24B_8000` | 036 | 2024 | 1 tx, $558,531.93 | 1 tx, $558,531.93 (lifetime $1463620.8) | match |
| R2 award `CONT_AWD_70RSAT18FR0000155_7001_HSHQDC12D00015_7001` | 070 | 2022 | 1 tx, $0.00 | 1 tx, $0.00 (lifetime $34223.65) | match |
| R2 award `CONT_AWD_36C25720F0223_3600_NNG15SD19B_8000` | 036 | 2026 | 1 tx, $-2,033.52 | 1 tx, $-2,033.52 (lifetime $409486.88) | match |
| R2 award `CONT_AWD_70FBR223F00000141_7022_70FA3018D00000002_7022` | 070 | 2023 | 1 tx, $3,430.80 | 1 tx, $3,430.80 (lifetime $2447.16) | match |
| R2 award `CONT_AWD_70T03020F6BCIO410_7013_NNG15SD27B_8000` | 070 | 2024 | 1 tx, $0.00 | 1 tx, $0.00 (lifetime $68500.0) | match |
| R2 award `CONT_AWD_75F40122F19018_7524_75F40120A00001_7524` | 075 | 2022 | 1 tx, $180,698.10 | 1 tx, $180,698.10 (lifetime $222764.23) | match |
| R2 award `CONT_AWD_75ACF122C00019_7590_-NONE-_-NONE-` | 075 | 2024 | 1 tx, $-30,720.00 | 1 tx, $-30,720.00 (lifetime $8655929.26) | match |
| R2 award `CONT_AWD_36C25720F0223_3600_NNG15SD19B_8000` | 036 | 2023 | 3 tx, $68,940.10 | 3 tx, $68,940.10 (lifetime $409486.88) | match |
| R2 award `CONT_AWD_1331L524F13OS0080_1301_1331L523D13OS0035_1301` | 013 | 2024 | 5 tx, $4,981,662.52 | 5 tx, $4,981,662.52 (lifetime $14041549.81) | match |
| R2 award `CONT_AWD_1333BJ24F00282021_1344_NNG15SD74B_8000` | 013 | 2025 | 1 tx, $515,824.70 | 1 tx, $515,824.70 (lifetime $1541662.57) | match |
| R2 award `CONT_AWD_70FB8019C00000011_7022_-NONE-_-NONE-` | 070 | 2023 | 1 tx, $-14,100.00 | 1 tx, $-14,100.00 (lifetime $3879929.71) | match |
| R2 award `CONT_AWD_2032H521F00702_2050_47QTCB21D0348_4732` | 020 | 2022 | 1 tx, $1,307,230.04 | 1 tx, $1,307,230.04 (lifetime $4925984.08) | match |
| R2 award `CONT_AWD_HSCETE12J00219_7012_HSHQDC09A00032_7001` | 070 | 2022 | 1 tx, $0.00 | 1 tx, $0.00 (lifetime $74562.84) | match |
| R3 agency-year | 013 | 2022 | $1,173,544,861.68 | $1,173,544,861.68 | 0.00 |
| R3 agency-year | 013 | 2023 | $1,315,663,689.24 | $1,315,663,689.24 | 0.00 |
| R3 agency-year | 013 | 2024 | $1,387,577,676.82 | $1,387,577,676.82 | 0.00 |
| R3 agency-year | 013 | 2025 | $1,358,090,856.19 | $1,358,090,856.19 | 0.00 |
| R3 agency-year | 013 | 2026 | $1,640,571,963.90 | $1,640,571,963.90 | 0.00 |
| R3 agency-year | 020 | 2022 | $1,819,975,487.12 | $1,819,975,487.12 | 0.00 |
| R3 agency-year | 020 | 2023 | $2,243,192,310.47 | $2,243,255,482.39 | -63,171.92 (row count short — see R1) |
| R3 agency-year | 020 | 2024 | $2,675,734,665.92 | $2,675,856,879.12 | -122,213.20 (row count short — see R1) |
| R3 agency-year | 020 | 2025 | $3,190,617,744.96 | $3,190,699,459.36 | -81,714.40 (row count short — see R1) |
| R3 agency-year | 020 | 2026 | $2,297,407,894.36 | $2,298,431,068.44 | -1,023,174.08 (row count short — see R1) |
| R3 agency-year | 028 | 2022 | $1,004,831,340.74 | $1,004,831,340.74 | 0.00 |
| R3 agency-year | 028 | 2023 | $1,052,732,490.79 | $1,052,732,490.79 | 0.00 |
| R3 agency-year | 028 | 2024 | $938,381,084.59 | $938,381,084.59 | 0.00 |
| R3 agency-year | 028 | 2025 | $781,780,087.36 | $781,780,087.36 | 0.00 |
| R3 agency-year | 028 | 2026 | $1,057,911,411.10 | $1,057,911,411.10 | 0.00 |
| R3 agency-year | 036 | 2022 | $6,730,049,177.23 | $6,730,049,177.23 | 0.00 |
| R3 agency-year | 036 | 2023 | $6,198,151,601.09 | $6,198,151,601.09 | 0.00 |
| R3 agency-year | 036 | 2024 | $6,872,740,873.75 | $6,872,740,873.75 | 0.00 |
| R3 agency-year | 036 | 2025 | $7,219,588,318.81 | $7,219,588,318.81 | 0.00 |
| R3 agency-year | 036 | 2026 | $8,596,116,559.36 | $8,596,116,559.36 | 0.00 |
| R3 agency-year | 070 | 2022 | $3,776,449,747.57 | $3,776,449,747.57 | 0.00 |
| R3 agency-year | 070 | 2023 | $4,146,356,227.22 | $4,146,356,227.22 | 0.00 |
| R3 agency-year | 070 | 2024 | $4,582,246,262.80 | $4,582,246,262.80 | 0.00 |
| R3 agency-year | 070 | 2025 | $4,596,020,513.99 | $4,596,020,513.99 | 0.00 |
| R3 agency-year | 070 | 2026 | $5,821,603,603.28 | $5,821,603,603.28 | 0.00 |
| R3 agency-year | 075 | 2022 | $5,518,703,581.60 | $5,518,703,581.60 | 0.00 |
| R3 agency-year | 075 | 2023 | $5,455,504,166.39 | $5,455,504,166.39 | 0.00 |
| R3 agency-year | 075 | 2024 | $5,513,022,707.43 | $5,513,022,707.43 | 0.00 |
| R3 agency-year | 075 | 2025 | $5,208,060,796.89 | $5,208,060,796.89 | 0.00 |
| R3 agency-year | 075 | 2026 | $5,697,146,007.06 | $5,697,146,007.06 | 0.00 |
