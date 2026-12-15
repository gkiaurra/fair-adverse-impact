import streamlit as st


st.set_page_config(
    page_title="How-to guide",
    page_icon="📖",
    layout="wide",
)

st.title("FAIR Hiring Audit Prototype: User Guide")
st.caption("A screening tool for HR generalists and talent acquisition staff.")
st.warning("Use synthetic data only.")

st.header("Read this first")
st.markdown(
    """
The tool compares selection rates between applicant groups and flags differences
that need human review. A flag is a screening signal, not proof of discrimination,
and the absence of a flag does not show a process is fair. The tool never decides
anything about an individual.

- Use only synthetic or approved non-sensitive data. Do not upload names, IDs,
  or real applicant records.
- Uploaded data stays in memory for your session only. It is discarded when you
  close the tab or press **Clear all data and logs** in the sidebar.
- Export anything you want to keep (the review log or usage log) before you
  leave. The app stores nothing after the session.
"""
)

st.header("Quick start (about 3 minutes)")
st.markdown(
    """
1. Open the app. If it shows a wake-up screen, wait a minute for it to load.
2. On tab **1. Upload and check**, click **Use the bundled synthetic sample (600 applicants)**.
3. Confirm the settings: group column `age_group`, outcome column `selected`,
   selected value `1`, and the qualified column `qualified` with value `1`.
4. Check that the setup check shows **155** counted as selected out of **600**.
5. Open tab **2. Adverse impact**. Read the group table, then the comparison of
   **40 and over** with **Under 40**.
6. Expected result: 35 of 178 selected versus 120 of 422, a ratio of 0.69,
   Fisher's exact p about 0.025, and the label
   **FLAG: possible disparity**.
"""
)

st.header("Step-by-step guide")

st.subheader("Tab 1: Upload and check")
st.markdown(
    """
1. Upload a CSV file, or use the bundled sample. Columns that look like direct
   identifiers (such as name, email, or zip) are removed automatically, with a
   notice.
2. Choose the settings below. Choosing the wrong selected value reverses every
   result, so check it carefully.

| Setting | What to choose |
| --- | --- |
| Group column | The column that holds the groups you are comparing (for example age group, gender, or race/ethnicity). |
| Outcome column | The column that records whether the applicant was selected. It must have two values. |
| Which value means SELECTED? | The value for a favorable outcome, such as `1` or `Yes`. |
| Include a qualified column | Optional. Turn on to see error-rate parity in tab 3. |
| Qualified column and value | The column and the value that mean the applicant met minimum qualifications. |

3. Read the **Setup check**: it shows the number of applicants, how many are
   counted as selected, and the overall selection rate. If the count looks
   backwards, change the selected value.
4. Read any warnings. Rows with missing values are excluded, and groups with
   fewer than 5 applicants are not reported.
"""
)

st.subheader("Tab 2: Adverse impact")
st.markdown(
    """
1. The **Selection rates by group** table shows each group's applicants, selected
   count, selection rate, ratio to the highest-rate group (AIR), and a text screen
   result. A chart shows the same rates.
2. Under **Compare two groups in detail**, choose a **focal group** (the group you
   are checking) and a **reference group** (usually the highest-rate group). The
   tool picks the lowest and highest by default.
3. Read the status line, then the results table. See the next section for what
   each measure means.
"""
)

st.subheader("Tab 3: Error-rate parity")
st.markdown(
    """
Available when you included a qualified column. It shows two rates for each group:

- **True positive rate (TPR):** the share of qualified applicants who were selected.
- **False positive rate (FPR):** the share of not-qualified applicants who were selected.

Large gaps between groups can suggest different error patterns. The qualified
label in the sample files is synthetic, so treat these rates as a demonstration.
"""
)

st.subheader("Tab 4: Explanation")
st.markdown(
    """
1. Choose **Standard** (default, no AI) or **AI-assisted** (sees aggregate numbers
   only; needs an API key set up by the owner).
2. Click **Generate explanation**.
3. Read the source and status line. If an AI explanation fails the automatic
   checks (a number that is not in the results, legal or conclusive wording,
   missing limitation wording, or too long), the tool replaces it with the
   standard explanation and says so.
4. Edit the text if needed, tick **I reviewed this explanation**, and use it only
   after a person has read it.
"""
)

st.subheader("Tab 5: Review log")
st.markdown(
    """
1. Choose your role (Analyst, Reviewer, or Owner), write your interpretation,
   choose a decision, and write the rationale and follow-up.
2. Decisions: **No action**, **Monitor**, **Investigate selection process**, or
   **Escalate to I-O or legal reviewer**.
3. Click **Add entry**, then **Download review log (CSV)** before you leave. Do
   not enter names or applicant details.
4. The **Session usage log** (no applicant data) can also be downloaded.
"""
)

st.header("How to read the results")
st.markdown(
    """
| Measure | Meaning |
| --- | --- |
| Selection rate | The share of a group that was selected. |
| Adverse impact ratio (AIR) | The focal group's rate divided by the reference group's rate. Below 0.80 is the four-fifths screening flag. |
| AIR 95% confidence interval | The range of plausible ratios. A wide range means the result is uncertain. |
| Fisher's exact p and z-test p | How unlikely the gap would be by chance alone. Below 0.05 suggests the gap is not just chance. Prefer Fisher's exact for small groups. |
| Selections needed to reach threshold | How many more focal-group selections would bring the ratio to 0.80. |

**Status labels**

| Label | What to do |
| --- | --- |
| FLAG: possible disparity (four-fifths screen and significance test) | Both signals point the same way. Send for human review. |
| FLAG: possible disparity (four-fifths screen only) | The ratio is low but the test is not significant. Check group sizes before reading much into it. |
| FLAG: possible disparity (significance test only) | The gap is significant but the ratio is above 0.80. Review. |
| No flag from these two screens | Neither screen flagged it. This does not prove the process is fair. |

A **Small cells** warning means a group is small or an expected count is below 5,
so the numbers can shift a lot with a few applicants.
"""
)

st.header("Practice with the three sample datasets")
st.markdown(
    """
| Dataset | Columns to choose | Expected result |
| --- | --- | --- |
| synthetic_applicants.csv (600) | Group `age_group`, `gender`, or `race_ethnicity`; outcome `selected`, value `1`; qualified `qualified`, value `1` | 40 and over vs. Under 40: ratio 0.69, flagged. Female vs. Male: ratio 0.99, no flag. |
| synthetic_applicants_2.csv (800) | Same columns, plus `minority_group` | Minority (combined) vs. Majority: ratio 0.69, flagged. Black or African American vs. White: 0.53, flagged. |
| synthetic_applicants_3.csv (700) | Group `sex`, `ethnicity`, or `age_band`; outcome `hired`, value `Yes`; qualified `meets_min_quals`, value `Yes` | No flags. A warning about 10 excluded rows appears, and one group with 4 applicants is not reported. |
"""
)

st.header("Troubleshooting")
st.markdown(
    """
| What you see | What to do |
| --- | --- |
| The page is slow or shows a wake-up screen | The app was idle. Wait a minute and reload. |
| 401 or access error | The app may not be public or needs a restart. Tell the owner. |
| The file could not be read as a CSV | Check that it is a plain CSV with a header row. |
| The outcome column has more than two values | Choose a column with only two values (selected or not). |
| The value does not appear in the outcome column | Choose a value that is in the list. |
| More than 25 categories in the group column | You probably chose an ID column. Choose a demographic group column. |
| Most applicants are counted as selected | The selected value may be reversed. Check it. |
| Groups with fewer than 5 applicants are not reported | This is by design, to protect privacy and avoid unstable results. |
| Calculation check failed, results hidden | Stop. Do not use the output. Report it to the owner. |
| AI explanation rejected | No action needed. The standard explanation is shown. |
"""
)

st.header("Settings you can change")
st.markdown(
    """
In the sidebar under **Screening settings**: the four-fifths threshold (default
0.80), the significance level (default 0.05), the minimum group size to report
(default 5), and the small-group caution level (default 30). Change them only
with input from your I-O or legal reviewer, and record the change in the review
log.
"""
)

st.header("Limits")
st.markdown(
    """
- Synthetic data only. The tool is not approved for real applicant data.
- The tool compares two groups at a time and does not adjust for multiple
  comparisons, job-relatedness, or other factors.
- Roles are labels in the log and are not enforced.
- Results show that a difference exists, not why.
"""
)

st.header("Glossary")
st.markdown(
    """
- **Focal group:** the group you are checking.
- **Reference group:** the group you compare against, usually the one with the
  highest selection rate.
- **Four-fifths rule:** a screening guideline that treats a ratio below 0.80 as
  a sign that a selection difference may need review (Equal Employment Opportunity
  Commission et al., 1978).
- **Screening signal:** a prompt for human review, not a conclusion.
"""
)
