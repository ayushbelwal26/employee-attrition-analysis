# Power BI Dashboard Layout Specification (3 Pages)

Canvas size for all pages: **16:9 (`1280 × 720` px)**.

---

## 0. Setup: Import Theme & Create Measures
1. Go to **View > Themes** dropdown > **Browse for themes** > select `powerbi/attrition_theme.json`.
2. Right-click `vw_employee_detail` in the **Data** pane > **New measure**, and paste each measure from `powerbi/measures.dax` one by one, setting the format string shown in each comment.

---

## Page 1: `Overview`

### Slicers (Left Panel, `X=20`)
1. **Department Slicer**
   - **Type:** Slicer (Vertical list or Dropdown)
   - **Field:** `vw_employee_detail[department]`
   - **Title:** `Department`
   - **Position:** `X=20, Y=20, W=200, H=160`
2. **Gender Slicer**
   - **Type:** Slicer (Tile or Vertical list)
   - **Field:** `vw_employee_detail[gender]`
   - **Title:** `Gender`
   - **Position:** `X=20, Y=195, W=200, H=130`
3. **Job Level Slicer**
   - **Type:** Slicer (Dropdown or Tile)
   - **Field:** `vw_employee_detail[job_level]`
   - **Title:** `Job Level`
   - **Position:** `X=20, Y=340, W=200, H=150`

### Top KPI Cards (`Y=20, H=110`)
4. **Card 1:** Measure `Total Employees` | Title: `Total Employees` | `X=240, Y=20, W=190, H=110`
5. **Card 2:** Measure `Attrition Count` | Title: `Attrition Count` | `X=445, Y=20, W=190, H=110`
6. **Card 3:** Measure `Attrition Rate %` | Title: `Attrition Rate %` *(set callout colour to `#D1495B`)* | `X=650, Y=20, W=190, H=110`
7. **Card 4:** Measure `Avg Monthly Income` | Title: `Avg Monthly Income` | `X=855, Y=20, W=195, H=110`
8. **Card 5:** Measure `Avg Years At Company` | Title: `Avg Years at Company` | `X=1065, Y=20, W=195, H=110`

### Main Charts (`Y=150, H=540`)
9. **Attrition Rate by Department**
   - **Type:** Clustered Bar Chart
   - **Y-axis:** `vw_employee_detail[department]`
   - **X-axis:** `[Attrition Rate %]`
   - **Tooltips:** `[Total Employees]`, `[Attrition Count]`
   - **Title:** `Attrition Rate by Department`
   - **Position:** `X=240, Y=150, W=500, H=540`
10. **Attrition Rate by Tenure Band**
    - **Type:** Clustered Column Chart
    - **X-axis:** `vw_employee_detail[tenure_band]` (sorted by `tenure_band_sort`)
    - **Y-axis:** `[Attrition Rate %]`
    - **Tooltips:** `[Total Employees]`, `[Attrition Count]`
    - **Title:** `Attrition Rate by Tenure Band`
    - **Position:** `X=760, Y=150, W=500, H=540`

---

## Page 2: `Drivers`

1. **Attrition Rate by Overtime**
   - **Type:** Clustered Column Chart
   - **X-axis:** `vw_employee_detail[overtime_flag]` (or `overtime_label`)
   - **Y-axis:** `[Attrition Rate %]`
   - **Title:** `Attrition Rate by Overtime`
   - **Position:** `X=240, Y=20, W=330, H=320`
2. **Attrition Rate by Salary Band**
   - **Type:** Clustered Column Chart
   - **X-axis:** `vw_employee_detail[salary_band]` (sorted by `salary_band_sort`)
   - **Y-axis:** `[Attrition Rate %]`
   - **Title:** `Attrition Rate by Salary Band`
   - **Position:** `X=585, Y=20, W=330, H=320`
3. **Attrition Rate by Age Band**
   - **Type:** Clustered Column Chart
   - **X-axis:** `vw_employee_detail[age_band]` (sorted by `age_band_sort`)
   - **Y-axis:** `[Attrition Rate %]`
   - **Title:** `Attrition Rate by Age Band`
   - **Position:** `X=930, Y=20, W=330, H=320`
4. **Attrition Rate by Marital Status**
   - **Type:** Clustered Bar Chart
   - **Y-axis:** `vw_employee_detail[marital_status]`
   - **X-axis:** `[Attrition Rate %]`
   - **Title:** `Attrition Rate by Marital Status`
   - **Position:** `X=240, Y=360, W=490, H=330`
5. **Job Role Ranking (with Department Drill-Down)**
   - **Type:** Clustered Bar Chart (or Matrix)
   - **Y-axis (Hierarchy):** `vw_employee_detail[department]` above `vw_employee_detail[job_role]`
   - **X-axis:** `[Attrition Rate %]`
   - **Tooltips:** `[Total Employees]`, `[Attrition Count]`, `[Attrition Rate vs Company Average]`
   - **Sort:** Descending by `[Attrition Rate %]`
   - **Title:** `Attrition Rate by Department & Job Role (Drill-Down)`
   - **Position:** `X=750, Y=360, W=510, H=330`
   - *Tip:* Enable **Drill down** (down-arrow icon in the visual header) so users can click a department to inspect its job roles.

---

## Page 3: `Employee Detail`

1. **Leavers Detail Table**
   - **Type:** Table
   - **Visual-level Filter:** `vw_employee_detail[attrition_flag]` is `1`
   - **Columns:** `employee_number`, `department`, `job_role`, `job_level`, `gender`, `tenure_band`, `monthly_income`, `years_at_company`, `overtime_flag`, `job_satisfaction`
   - **Conditional Formatting:**
     - Right-click `monthly_income` in **Columns** > **Conditional formatting > Data bars** (neutral grey `#A0AEC0`).
     - Right-click `overtime_flag` in **Columns** > **Conditional formatting > Background color** (highlight `1` in `#D1495B` at 25% opacity).
   - **Title:** `Leaver Profiles (Attrition = Yes)`
   - **Position:** `X=240, Y=20, W=1020, H=670`

---

## Syncing Slicers Across All 3 Pages
1. Select **View > Sync slicers** to open the **Sync slicers** pane.
2. On **Overview**, click the **Department**, **Gender**, and **Job Level** slicers one by one.
3. In the **Sync slicers** pane, check both **Sync** and **Visible** for `Overview`, `Drivers`, and `Employee Detail` (copying the slicer visuals to `X=20` on Pages 2 and 3 so every page shares the exact same left-hand slicer panel).
