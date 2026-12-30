# Project Overview

# Employee Data Analysis Report

**Prepared for:** Senior Management\
**Dataset size:** 20 employees\
**Reporting basis:** Supplied employee data analysis results

------------------------------------------------------------------------

## 1. Executive Summary

The dataset contains a small sample of **20 employees** across four
departments: Finance, HR, IT, and Marketing, with five employees in each
department. The overall average age is **32.80 years**, average salary
is **\$80,850**, and average experience is **8.30 years**.

Five employees have left, resulting in an overall attrition rate of
**25.00%**. HR has the highest department attrition rate at **40.00%**
(2 of 5 employees), while Finance, IT, and Marketing each report
**20.00%** (1 of 5 employees).

IT has the highest average salary (**\$89,600**) and HR has the lowest
(**\$72,000**). The supplied correlation results show a strong positive
association between experience and salary (**r = 0.92**). This indicates
that higher experience is associated with higher salary in this sample;
it does not establish that experience causes higher salary.

Because the dataset includes only 20 employees, the findings should be
treated as indicative rather than representative of the wider workforce.
Management should validate the patterns with a larger dataset and
investigate HR attrition before making organization-wide decisions.

## 2. Overall Employee Statistics

  Measure                         Result
  ------------------------ -------------
  Total employees                     20
  Average age                32.80 years
  Average salary             \$80,850.00
  Average experience          8.30 years
  Employees who left                   5
  Overall attrition rate          25.00%

The sample is evenly distributed across the four departments, with five
employees in each. The attrition rate represents five departures among
the 20 employees in the dataset.

## 3. Department-wise Employee Analysis

  ------------------------------------------------------------------------
  Department   Employee count Average salary        Average        Average
                                                 experience    performance
  ------------ -------------- -------------- -------------- --------------
  Finance                   5       \$79,800      7.8 years            3.8

  HR                        5       \$72,000      8.2 years            3.8

  IT                        5       \$89,600      7.8 years            4.2

  Marketing                 5       \$82,000      9.4 years            4.0
  ------------------------------------------------------------------------

**Key observations:**

-   **IT has the highest average salary** at \$89,600.
-   **HR has the lowest average salary** at \$72,000.
-   Marketing has the highest average experience at 9.4 years.
-   IT has the highest average performance rating at 4.2.
-   Finance and HR have the same average performance rating of 3.8.

Each department has the same number of employees in this sample. The
averages describe this dataset only and do not, by themselves, explain
why departmental differences exist.

## 4. Salary Analysis

The overall average salary is **\$80,850**.

  Department     Average salary
  ------------ ----------------
  IT                   \$89,600
  Marketing            \$82,000
  Finance              \$79,800
  HR                   \$72,000

**Findings:**

-   IT ranks highest in average salary.
-   HR ranks lowest in average salary.
-   The difference between the highest and lowest departmental averages
    is **\$17,600**.
-   Marketing's average salary is \$82,000, followed by Finance at
    \$79,800.

The supplied data does not include salary bands, job levels, roles,
location, tenure-specific pay, or compensation policy. Therefore, the
differences cannot be assessed as evidence of pay inequity or explained
by role mix from the available information.

## 5. Employee Experience Analysis

The overall average experience is **8.30 years**.

  Department     Average experience
  ------------ --------------------
  Marketing               9.4 years
  HR                      8.2 years
  Finance                 7.8 years
  IT                      7.8 years

Marketing has the highest average experience, while Finance and IT have
the lowest departmental averages.

The correlation matrix reports a strong positive relationship between
experience and salary (**r = 0.92**). In this sample, employees with
more experience tend to have higher salaries. This is an association,
not proof of causation. Other factors---such as role, seniority, job
level, location, or specialist skills---may also influence salary, but
those factors are not supplied.

## 6. Performance Analysis

  Department     Average performance
  ------------ ---------------------
  IT                             4.2
  Marketing                      4.0
  Finance                        3.8
  HR                             3.8

IT has the highest average performance rating at 4.2. Marketing follows
at 4.0. Finance and HR both have an average rating of 3.8.

The correlation between salary and performance rating is **0.88**,
indicating a strong positive association in the supplied results. This
does not show that higher salary causes higher performance, or that
higher performance causes higher salary. The sample size and lack of
information about the rating scale, role mix, and evaluation process
limit interpretation.

## 7. Employee Attrition Analysis

  Department      Employees   Employees left   Attrition rate
  ------------- ----------- ---------------- ----------------
  HR                      5                2           40.00%
  Finance                 5                1           20.00%
  IT                      5                1           20.00%
  Marketing               5                1           20.00%
  **Overall**        **20**            **5**       **25.00%**

**Key observations:**

-   HR has the highest attrition rate at **40.00%**.
-   Finance, IT, and Marketing each have an attrition rate of
    **20.00%**.
-   HR accounts for two of the five departures in the dataset.

The HR result is a signal for further investigation, not evidence of the
cause of departures. The dataset does not provide reasons for leaving,
dates of departure, tenure at exit, role details, or other contextual
information. With only five employees in HR, one additional departure
would materially change the department rate.

## 8. Correlation and Trends

The supplied correlation matrix reports the following relationships:

  Variable pair                             Correlation
  --------------------------------------- -------------
  Age and experience                               1.00
  Age and salary                                   0.91
  Experience and salary                            0.92
  Salary and performance rating                    0.88
  Experience and performance rating                0.83
  Age and performance rating                       0.84
  Training hours and experience                    0.97
  Training hours and salary                        0.92
  Training hours and performance rating            0.88
  Age and training hours                           0.97

**Interpretation:**

-   Experience and salary have a strong positive correlation (**0.92**).
-   Salary and performance rating also have a strong positive
    correlation (**0.88**).
-   Training hours are strongly positively correlated with experience
    (**0.97**), salary (**0.92**), and performance rating (**0.88**).
-   Age and experience have a reported correlation of **1.00**,
    indicating a perfect positive linear relationship in the supplied
    matrix.

**Important limitations:**

Correlation does not establish causation. For example, the association
between training hours and performance does not demonstrate that
additional training caused higher performance. The variables may be
related to other factors, and the small sample makes the correlations
particularly sensitive to individual observations.

The perfect age--experience correlation should be checked against the
underlying records and calculation method. The supplied results do not
include the employee-level data needed to verify it. The correlation
matrix also does not establish whether relationships are statistically
significant.

## 9. Key Business Insights

1.  **HR attrition warrants attention.** HR has a 40.00% attrition rate,
    twice the 20.00% rate reported for each other department. The
    reasons are not available and should be investigated before drawing
    conclusions.
2.  **Departmental salary averages differ.** IT has the highest average
    salary (\$89,600), while HR has the lowest (\$72,000), a difference
    of \$17,600. Role and grade information is needed to interpret the
    gap.
3.  **Experience is strongly associated with salary.** The reported
    correlation is 0.92. This may reflect experience-related
    differences, but other explanatory factors have not been assessed.
4.  **IT has the highest average performance rating.** Its average is
    4.2, compared with 3.8 in Finance and HR and 4.0 in Marketing.
5.  **Training hours correlate with several workforce measures.** The
    reported correlations are high, but they do not demonstrate a
    training impact or establish the direction of influence.
6.  **The sample is limited.** Each department contains only five
    employees. Department-level rates and averages may change
    substantially with a few additional records.

## 10. Recommendations for Management

1.  **Investigate HR attrition.** Review available exit feedback,
    retention information, workload, role mix, management feedback, and
    employee engagement indicators. Do not assume a cause from the
    attrition rate alone.
2.  **Validate compensation differences.** Compare salaries using
    relevant job roles, grades, responsibilities, experience, location,
    and established pay ranges before considering any compensation
    action.
3.  **Review the experience--salary relationship.** Use a larger dataset
    and control for role, job level, and other relevant factors to
    understand what contributes to salary variation.
4.  **Evaluate training effectiveness.** Track training participation
    alongside defined pre- and post-training performance measures. Use
    an appropriate evaluation design before attributing performance
    changes to training.
5.  **Review performance measurement consistency.** Confirm the rating
    scale, assessment period, and application of performance criteria
    across departments.
6.  **Improve workforce analytics.** Expand the dataset and include
    relevant fields such as role, grade, tenure, departure date, reason
    for leaving, location, and training details where appropriate and
    permitted.
7.  **Monitor attrition over time.** Track department-level departures
    and headcount across consistent reporting periods. Avoid relying on
    a single small-sample snapshot for workforce planning decisions.

These are organization- and process-level recommendations. The available
data does not support employee-level hiring, promotion, or termination
recommendations.

## 11. Conclusion

The analysis of this 20-employee sample identifies several patterns for
management review. Overall attrition is 25.00%, with HR showing the
highest department attrition rate at 40.00%. IT has the highest average
salary (\$89,600) and the highest average performance rating (4.2),
while HR has the lowest average salary (\$72,000). Experience and salary
show a strong positive correlation of 0.92.

These results are descriptive and exploratory. They do not establish
causes, and the small sample limits generalization to the wider
organization. Management should investigate the HR attrition pattern,
validate compensation differences using job-related context, and repeat
the analysis with a larger and more complete dataset before making
broader workforce decisions.

------------------------------------------------------------------------

**Data and interpretation note:** This report uses only the numerical
results supplied. No employee-level records, additional metrics, causal
conclusions, or unsupported business facts have been introduced.
