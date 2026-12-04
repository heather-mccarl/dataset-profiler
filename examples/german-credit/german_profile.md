# Profile of german.data

- File SHA256: `b21f3d81db8071257d5ff1deaeba1fd4303b62712e6fcc9715c7a86202cb5871`
- Rows: 1,000   Columns: 21
- Exact duplicate rows: 0
- Columns with any missing value: 0

## Overview

| # | Column | Kind | Missing % | Distinct | Summary |
|---|--------|------|-----------|----------|---------|
| 1 | checking_account_status | categorical_code_or_text | 0.0 | 4 | 4 distinct values; most common A14 (39.4%); text length 3; 0 rare (<1%) |
| 2 | duration_months | numeric_continuous | 0.0 | 33 | integers from 4 to 72; strongly right-skewed (long upper tail); 33 distinct values; 70 IQR outliers |
| 3 | credit_history | categorical_code_or_text | 0.0 | 5 | 5 distinct values; most common A32 (53.0%); text length 3; 0 rare (<1%) |
| 4 | purpose | categorical_code_or_text | 0.0 | 10 | 10 distinct values; most common A43 (28.0%); text length 3 to 4; 1 rare (<1%) |
| 5 | credit_amount | numeric_continuous | 0.0 | 921 | integers from 250 to 18,424; strongly right-skewed (long upper tail); 921 distinct values; 72 IQR outliers |
| 6 | savings_account_bonds | categorical_code_or_text | 0.0 | 5 | 5 distinct values; most common A61 (60.3%); text length 3; 0 rare (<1%) |
| 7 | present_employment_since | categorical_code_or_text | 0.0 | 5 | 5 distinct values; most common A73 (33.9%); text length 3; 0 rare (<1%) |
| 8 | installment_rate_pct_income | numeric_coded_or_ordinal | 0.0 | 4 | 4 distinct numeric values from 1 to 4; most common 4 (47.6%) |
| 9 | personal_status_and_sex | categorical_code_or_text | 0.0 | 4 | 4 distinct values; most common A93 (54.8%); text length 3; 0 rare (<1%) |
| 10 | other_debtors_guarantors | categorical_code_or_text | 0.0 | 3 | 3 distinct values; most common A101 (90.7%); text length 4; 0 rare (<1%) |
| 11 | present_residence_since | numeric_coded_or_ordinal | 0.0 | 4 | 4 distinct numeric values from 1 to 4; most common 4 (41.3%) |
| 12 | property | categorical_code_or_text | 0.0 | 4 | 4 distinct values; most common A123 (33.2%); text length 4; 0 rare (<1%) |
| 13 | age_years | numeric_continuous | 0.0 | 53 | integers from 19 to 75; strongly right-skewed (long upper tail); 53 distinct values; 23 IQR outliers |
| 14 | other_installment_plans | categorical_code_or_text | 0.0 | 3 | 3 distinct values; most common A143 (81.4%); text length 4; 0 rare (<1%) |
| 15 | housing | categorical_code_or_text | 0.0 | 3 | 3 distinct values; most common A152 (71.3%); text length 4; 0 rare (<1%) |
| 16 | existing_credits_this_bank | numeric_coded_or_ordinal | 0.0 | 4 | 4 distinct numeric values from 1 to 4; most common 1 (63.3%) |
| 17 | job | categorical_code_or_text | 0.0 | 4 | 4 distinct values; most common A173 (63.0%); text length 4; 0 rare (<1%) |
| 18 | people_liable_maintenance | numeric_coded_or_ordinal | 0.0 | 2 | 2 distinct numeric values from 1 to 2; most common 1 (84.5%) |
| 19 | telephone | categorical_code_or_text | 0.0 | 2 | 2 distinct values; most common A191 (59.6%); text length 4; 0 rare (<1%) |
| 20 | foreign_worker | categorical_code_or_text | 0.0 | 2 | 2 distinct values; most common A201 (96.3%); text length 4; 0 rare (<1%) |
| 21 | class_label | numeric_coded_or_ordinal | 0.0 | 2 | 2 distinct numeric values from 1 to 2; most common 1 (70.0%) |

## Column detail

### 1. checking_account_status  (categorical_code_or_text)

- Missing: 0 (0.0%)
- Shape: 4 distinct values; most common A14 (39.4%); text length 3; 0 rare (<1%)
- Value formats (A=letter, 9=digit): A99 (100.0%)
- Values (% of non-missing): [all values] A11=274 (27.4%); A12=269 (26.9%); A13=63 (6.3%); A14=394 (39.4%)
- To document: Define every code in plain language

```
Distribution (% of non-missing; bars scaled to the largest):
A11 |    274  27.4% #####################
A12 |    269  26.9% ####################
A13 |     63   6.3% #####
A14 |    394  39.4% ##############################
```

### 2. duration_months  (numeric_continuous)

- Missing: 0 (0.0%)
- Min 4 | Q1 12 | Median 18 | Q3 24 | Max 72
- Mean 20.903 | Std 12.0588 | Skew 1.094
- Zeros: 0 (0.0% of non-missing) | Negatives: 0
- Shape: integers from 4 to 72; strongly right-skewed (long upper tail); 33 distinct values; 70 IQR outliers
- Value formats (A=letter, 9=digit): 99 (85.7%); 9 (14.3%)
- Values (% of non-missing): [top 10 of 33] 24=184 (18.4%); 12=179 (17.9%); 18=113 (11.3%); 36=83 (8.3%); 6=75 (7.5%); 15=64 (6.4%); 9=49 (4.9%); 48=48 (4.8%); 30=40 (4.0%); 21=30 (3.0%)
- To document: Define unit and valid range | 70 IQR outliers: confirm they are real

```
Histogram (10 equal-width bins):
             4.0 to         10.8 |    171 ###############
            10.8 to         17.6 |    262 #######################
            17.6 to         24.4 |    337 ##############################
            24.4 to         31.2 |     57 #####
            31.2 to         38.0 |     86 ########
            38.0 to         44.8 |     17 ##
            44.8 to         51.6 |     54 #####
            51.6 to         58.4 |      2 
            58.4 to         65.2 |     13 #
            65.2 to         72.0 |      1 
```

### 3. credit_history  (categorical_code_or_text)

- Missing: 0 (0.0%)
- Shape: 5 distinct values; most common A32 (53.0%); text length 3; 0 rare (<1%)
- Value formats (A=letter, 9=digit): A99 (100.0%)
- Values (% of non-missing): [all values] A30=40 (4.0%); A31=49 (4.9%); A32=530 (53.0%); A33=88 (8.8%); A34=293 (29.3%)
- To document: Define every code in plain language

```
Distribution (% of non-missing; bars scaled to the largest):
A30 |     40   4.0% ##
A31 |     49   4.9% ###
A32 |    530  53.0% ##############################
A33 |     88   8.8% #####
A34 |    293  29.3% #################
```

### 4. purpose  (categorical_code_or_text)

- Missing: 0 (0.0%)
- Shape: 10 distinct values; most common A43 (28.0%); text length 3 to 4; 1 rare (<1%)
- Value formats (A=letter, 9=digit): A99 (98.8%); A999 (1.2%)
- Values (% of non-missing): [all values] A40=234 (23.4%); A41=103 (10.3%); A42=181 (18.1%); A43=280 (28.0%); A44=12 (1.2%); A45=22 (2.2%); A46=50 (5.0%); A48=9 (0.9%); A49=97 (9.7%); A410=12 (1.2%)
- To document: Define every code in plain language | 1 rare value(s): check for typos or unused codes

```
Distribution (% of non-missing; bars scaled to the largest):
A40  |    234  23.4% #########################
A41  |    103  10.3% ###########
A42  |    181  18.1% ###################
A43  |    280  28.0% ##############################
A44  |     12   1.2% #
A45  |     22   2.2% ##
A46  |     50   5.0% #####
A48  |      9   0.9% #
A49  |     97   9.7% ##########
A410 |     12   1.2% #
```

### 5. credit_amount  (numeric_continuous)

- Missing: 0 (0.0%)
- Min 250 | Q1 1,365.50 | Median 2,319.50 | Q3 3,972.25 | Max 18,424
- Mean 3271.258 | Std 2822.7369 | Skew 1.95
- Zeros: 0 (0.0% of non-missing) | Negatives: 0
- Shape: integers from 250 to 18,424; strongly right-skewed (long upper tail); 921 distinct values; 72 IQR outliers
- Value formats (A=letter, 9=digit): 9999 (84.4%); 999 (11.6%); 99999 (4.0%)
- Values (% of non-missing): [top 10 of 921] 1393=3 (0.3%); 1262=3 (0.3%); 1478=3 (0.3%); 1258=3 (0.3%); 1275=3 (0.3%); 1169=2 (0.2%); 1295=2 (0.2%); 1199=2 (0.2%); 1282=2 (0.2%); 2241=2 (0.2%)
- To document: Define unit and valid range | 72 IQR outliers: confirm they are real

```
Histogram (10 equal-width bins):
           250.0 to      2,067.4 |    445 ##############################
         2,067.4 to      3,884.8 |    293 ####################
         3,884.8 to      5,702.2 |     97 #######
         5,702.2 to      7,519.6 |     80 #####
         7,519.6 to      9,337.0 |     38 ###
         9,337.0 to     11,154.4 |     19 #
        11,154.4 to     12,971.8 |     14 #
        12,971.8 to     14,789.2 |      8 #
        14,789.2 to     16,606.6 |      5 
        16,606.6 to     18,424.0 |      1 
```

### 6. savings_account_bonds  (categorical_code_or_text)

- Missing: 0 (0.0%)
- Shape: 5 distinct values; most common A61 (60.3%); text length 3; 0 rare (<1%)
- Value formats (A=letter, 9=digit): A99 (100.0%)
- Values (% of non-missing): [all values] A61=603 (60.3%); A62=103 (10.3%); A63=63 (6.3%); A64=48 (4.8%); A65=183 (18.3%)
- To document: Define every code in plain language

```
Distribution (% of non-missing; bars scaled to the largest):
A61 |    603  60.3% ##############################
A62 |    103  10.3% #####
A63 |     63   6.3% ###
A64 |     48   4.8% ##
A65 |    183  18.3% #########
```

### 7. present_employment_since  (categorical_code_or_text)

- Missing: 0 (0.0%)
- Shape: 5 distinct values; most common A73 (33.9%); text length 3; 0 rare (<1%)
- Value formats (A=letter, 9=digit): A99 (100.0%)
- Values (% of non-missing): [all values] A71=62 (6.2%); A72=172 (17.2%); A73=339 (33.9%); A74=174 (17.4%); A75=253 (25.3%)
- To document: Define every code in plain language

```
Distribution (% of non-missing; bars scaled to the largest):
A71 |     62   6.2% #####
A72 |    172  17.2% ###############
A73 |    339  33.9% ##############################
A74 |    174  17.4% ###############
A75 |    253  25.3% ######################
```

### 8. installment_rate_pct_income  (numeric_coded_or_ordinal)

- Missing: 0 (0.0%)
- Min 1 | Q1 2 | Median 3 | Q3 4 | Max 4
- Mean 2.973 | Std 1.1187 | Skew -0.531
- Zeros: 0 (0.0% of non-missing) | Negatives: 0
- Shape: 4 distinct numeric values from 1 to 4; most common 4 (47.6%)
- Value formats (A=letter, 9=digit): 9 (100.0%)
- Values (% of non-missing): [all values] 1=136 (13.6%); 2=231 (23.1%); 3=157 (15.7%); 4=476 (47.6%)
- To document: Define unit and valid range | Define the meaning of each coded value

```
Distribution (% of non-missing; bars scaled to the largest):
1 |    136  13.6% #########
2 |    231  23.1% ###############
3 |    157  15.7% ##########
4 |    476  47.6% ##############################
```

### 9. personal_status_and_sex  (categorical_code_or_text)

- Missing: 0 (0.0%)
- Shape: 4 distinct values; most common A93 (54.8%); text length 3; 0 rare (<1%)
- Value formats (A=letter, 9=digit): A99 (100.0%)
- Values (% of non-missing): [all values] A91=50 (5.0%); A92=310 (31.0%); A93=548 (54.8%); A94=92 (9.2%)
- To document: Define every code in plain language | Sensitive/protected attribute: note any fair-lending relevance and how it is encoded

```
Distribution (% of non-missing; bars scaled to the largest):
A91 |     50   5.0% ###
A92 |    310  31.0% #################
A93 |    548  54.8% ##############################
A94 |     92   9.2% #####
```

### 10. other_debtors_guarantors  (categorical_code_or_text)

- Missing: 0 (0.0%)
- Shape: 3 distinct values; most common A101 (90.7%); text length 4; 0 rare (<1%)
- Value formats (A=letter, 9=digit): A999 (100.0%)
- Values (% of non-missing): [all values] A101=907 (90.7%); A102=41 (4.1%); A103=52 (5.2%)
- To document: Define every code in plain language

```
Distribution (% of non-missing; bars scaled to the largest):
A101 |    907  90.7% ##############################
A102 |     41   4.1% #
A103 |     52   5.2% ##
```

### 11. present_residence_since  (numeric_coded_or_ordinal)

- Missing: 0 (0.0%)
- Min 1 | Q1 2 | Median 3 | Q3 4 | Max 4
- Mean 2.845 | Std 1.1037 | Skew -0.273
- Zeros: 0 (0.0% of non-missing) | Negatives: 0
- Shape: 4 distinct numeric values from 1 to 4; most common 4 (41.3%)
- Value formats (A=letter, 9=digit): 9 (100.0%)
- Values (% of non-missing): [all values] 1=130 (13.0%); 2=308 (30.8%); 3=149 (14.9%); 4=413 (41.3%)
- To document: Define unit and valid range | Define the meaning of each coded value

```
Distribution (% of non-missing; bars scaled to the largest):
1 |    130  13.0% #########
2 |    308  30.8% ######################
3 |    149  14.9% ###########
4 |    413  41.3% ##############################
```

### 12. property  (categorical_code_or_text)

- Missing: 0 (0.0%)
- Shape: 4 distinct values; most common A123 (33.2%); text length 4; 0 rare (<1%)
- Value formats (A=letter, 9=digit): A999 (100.0%)
- Values (% of non-missing): [all values] A121=282 (28.2%); A122=232 (23.2%); A123=332 (33.2%); A124=154 (15.4%)
- To document: Define every code in plain language

```
Distribution (% of non-missing; bars scaled to the largest):
A121 |    282  28.2% #########################
A122 |    232  23.2% #####################
A123 |    332  33.2% ##############################
A124 |    154  15.4% ##############
```

### 13. age_years  (numeric_continuous)

- Missing: 0 (0.0%)
- Min 19 | Q1 27 | Median 33 | Q3 42 | Max 75
- Mean 35.546 | Std 11.3755 | Skew 1.021
- Zeros: 0 (0.0% of non-missing) | Negatives: 0
- Shape: integers from 19 to 75; strongly right-skewed (long upper tail); 53 distinct values; 23 IQR outliers
- Value formats (A=letter, 9=digit): 99 (100.0%)
- Values (% of non-missing): [top 10 of 53] 27=51 (5.1%); 26=50 (5.0%); 23=48 (4.8%); 24=44 (4.4%); 28=43 (4.3%); 25=41 (4.1%); 35=40 (4.0%); 30=40 (4.0%); 36=39 (3.9%); 31=38 (3.8%)
- To document: Define unit and valid range | 23 IQR outliers: confirm they are real | Sensitive/protected attribute: note any fair-lending relevance and how it is encoded

```
Histogram (10 equal-width bins):
            19.0 to         24.6 |    149 #################
            24.6 to         30.2 |    262 ##############################
            30.2 to         35.8 |    177 ####################
            35.8 to         41.4 |    155 ##################
            41.4 to         47.0 |     89 ##########
            47.0 to         52.6 |     72 ########
            52.6 to         58.2 |     42 #####
            58.2 to         63.8 |     26 ###
            63.8 to         69.4 |     21 ##
            69.4 to         75.0 |      7 #
```

### 14. other_installment_plans  (categorical_code_or_text)

- Missing: 0 (0.0%)
- Shape: 3 distinct values; most common A143 (81.4%); text length 4; 0 rare (<1%)
- Value formats (A=letter, 9=digit): A999 (100.0%)
- Values (% of non-missing): [all values] A141=139 (13.9%); A142=47 (4.7%); A143=814 (81.4%)
- To document: Define every code in plain language

```
Distribution (% of non-missing; bars scaled to the largest):
A141 |    139  13.9% #####
A142 |     47   4.7% ##
A143 |    814  81.4% ##############################
```

### 15. housing  (categorical_code_or_text)

- Missing: 0 (0.0%)
- Shape: 3 distinct values; most common A152 (71.3%); text length 4; 0 rare (<1%)
- Value formats (A=letter, 9=digit): A999 (100.0%)
- Values (% of non-missing): [all values] A151=179 (17.9%); A152=713 (71.3%); A153=108 (10.8%)
- To document: Define every code in plain language

```
Distribution (% of non-missing; bars scaled to the largest):
A151 |    179  17.9% ########
A152 |    713  71.3% ##############################
A153 |    108  10.8% #####
```

### 16. existing_credits_this_bank  (numeric_coded_or_ordinal)

- Missing: 0 (0.0%)
- Min 1 | Q1 1 | Median 1 | Q3 2 | Max 4
- Mean 1.407 | Std 0.5777 | Skew 1.273
- Zeros: 0 (0.0% of non-missing) | Negatives: 0
- Shape: 4 distinct numeric values from 1 to 4; most common 1 (63.3%)
- Value formats (A=letter, 9=digit): 9 (100.0%)
- Values (% of non-missing): [all values] 1=633 (63.3%); 2=333 (33.3%); 3=28 (2.8%); 4=6 (0.6%)
- To document: Define unit and valid range | Define the meaning of each coded value

```
Distribution (% of non-missing; bars scaled to the largest):
1 |    633  63.3% ##############################
2 |    333  33.3% ################
3 |     28   2.8% #
4 |      6   0.6% #
```

### 17. job  (categorical_code_or_text)

- Missing: 0 (0.0%)
- Shape: 4 distinct values; most common A173 (63.0%); text length 4; 0 rare (<1%)
- Value formats (A=letter, 9=digit): A999 (100.0%)
- Values (% of non-missing): [all values] A171=22 (2.2%); A172=200 (20.0%); A173=630 (63.0%); A174=148 (14.8%)
- To document: Define every code in plain language

```
Distribution (% of non-missing; bars scaled to the largest):
A171 |     22   2.2% #
A172 |    200  20.0% ##########
A173 |    630  63.0% ##############################
A174 |    148  14.8% #######
```

### 18. people_liable_maintenance  (numeric_coded_or_ordinal)

- Missing: 0 (0.0%)
- Min 1 | Q1 1 | Median 1 | Q3 1 | Max 2
- Mean 1.155 | Std 0.3621 | Skew 1.909
- Zeros: 0 (0.0% of non-missing) | Negatives: 0
- Shape: 2 distinct numeric values from 1 to 2; most common 1 (84.5%)
- Value formats (A=letter, 9=digit): 9 (100.0%)
- Values (% of non-missing): [all values] 1=845 (84.5%); 2=155 (15.5%)
- To document: Define unit and valid range | Define the meaning of each coded value

```
Distribution (% of non-missing; bars scaled to the largest):
1 |    845  84.5% ##############################
2 |    155  15.5% ######
```

### 19. telephone  (categorical_code_or_text)

- Missing: 0 (0.0%)
- Shape: 2 distinct values; most common A191 (59.6%); text length 4; 0 rare (<1%)
- Value formats (A=letter, 9=digit): A999 (100.0%)
- Values (% of non-missing): [all values] A191=596 (59.6%); A192=404 (40.4%)
- To document: Define every code in plain language

```
Distribution (% of non-missing; bars scaled to the largest):
A191 |    596  59.6% ##############################
A192 |    404  40.4% ####################
```

### 20. foreign_worker  (categorical_code_or_text)

- Missing: 0 (0.0%)
- Shape: 2 distinct values; most common A201 (96.3%); text length 4; 0 rare (<1%)
- Value formats (A=letter, 9=digit): A999 (100.0%)
- Values (% of non-missing): [all values] A201=963 (96.3%); A202=37 (3.7%)
- To document: Define every code in plain language | Sensitive/protected attribute: note any fair-lending relevance and how it is encoded

```
Distribution (% of non-missing; bars scaled to the largest):
A201 |    963  96.3% ##############################
A202 |     37   3.7% #
```

### 21. class_label  (numeric_coded_or_ordinal)

- Missing: 0 (0.0%)
- Min 1 | Q1 1 | Median 1 | Q3 2 | Max 2
- Mean 1.3 | Std 0.4585 | Skew 0.874
- Zeros: 0 (0.0% of non-missing) | Negatives: 0
- Shape: 2 distinct numeric values from 1 to 2; most common 1 (70.0%)
- Value formats (A=letter, 9=digit): 9 (100.0%)
- Values (% of non-missing): [all values] 1=700 (70.0%); 2=300 (30.0%)
- To document: Define unit and valid range | Define the meaning of each coded value | Target/label: document each value's meaning, and whether the source explains how and by whom labels were assigned

```
Distribution (% of non-missing; bars scaled to the largest):
1 |    700  70.0% ##############################
2 |    300  30.0% #############
```
