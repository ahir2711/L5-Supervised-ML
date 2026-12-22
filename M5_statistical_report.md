# M5 Statistical Report - Govt vs Private School Marks (L4)

## 1. Question
Kya Private School ke Class 10 Marks Govt School se zyada hai?

## 2. Data & Summary
| Group | n | Mean | Median | SD | 95% CI for Mean |
|---|---|---|---|---|---|
| Govt School | 60 | 56.30 | 55.47 | 9.99 | (53.77, 58.83) |
| Private School | 60 | 67.96 | 67.69 | 9.43 | (65.58, 70.35) |

## 3. Finding + Uncertainty
Difference = +11.66 marks, 95% CI = (8.19, 15.14)
Bootstrap 95% CI = (8.14, 15.06) - Same result, robust hai
Cohen's d = 1.20 = Large Effect, t = 6.57, p < 0.001
Matlab farak chance se nahi hai, real hai.

## 4. Limitations - Ye Sabse Jaruri Hai, Viva Me Ye Puchega
1. Synthetic Data: Real data nahi hai, isliye Gujarat ke sab schools par lagu nahi kar sakte.
2. Confounders: Private me amir families, zyada tuition, English medium ho sakta hai. Sirf School ki wajah se marks zyada hai, ye prove nahi hota. Correlation != Causation.
3. Sampling Bias: Sirf 2 schools, 60-60 students. Poora Gujarat represent nahi karta.
4. No Random Assignment: Students ne khud school chuna, experiment nahi tha.
5. Uncertainty: Asli difference 8.19 se 15.14 ke beech kahi bhi ho sakta hai, exact 11.66 nahi hai.
6. Other Factors: Teacher, attendance, parental education measure nahi kiya.

## 5. Conclusion
Private School ke marks 8-15 marks zyada hai, effect bada hai, par iska matlab ye nahi ki Private School hi wajah hai. Aage ke liye bada sample + confounders control karke study chahiye.