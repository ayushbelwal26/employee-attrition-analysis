-- 05_validation.sql — PL/SQL validation comparing staging, fact, and view totals

DECLARE
    v_stg_cnt    NUMBER;
    v_stg_attr   NUMBER;
    v_fact_cnt   NUMBER;
    v_fact_attr  NUMBER;
    v_view_cnt   NUMBER;
    v_view_attr  NUMBER;
BEGIN
    SELECT COUNT(*), NVL(SUM(attrition_flag), 0)
    INTO v_stg_cnt, v_stg_attr
    FROM stg_employees;

    SELECT COUNT(*), NVL(SUM(attrition_flag), 0)
    INTO v_fact_cnt, v_fact_attr
    FROM fact_employee;

    SELECT COUNT(*), NVL(SUM(attrition_flag), 0)
    INTO v_view_cnt, v_view_attr
    FROM vw_employee_detail;

    DBMS_OUTPUT.PUT_LINE('stg_employees:      rows=' || v_stg_cnt  || ', attrition=' || v_stg_attr);
    DBMS_OUTPUT.PUT_LINE('fact_employee:      rows=' || v_fact_cnt || ', attrition=' || v_fact_attr);
    DBMS_OUTPUT.PUT_LINE('vw_employee_detail: rows=' || v_view_cnt || ', attrition=' || v_view_attr);

    IF v_stg_cnt = v_fact_cnt AND v_fact_cnt = v_view_cnt THEN
        DBMS_OUTPUT.PUT_LINE('ROW COUNT CHECK: PASS');
    ELSE
        DBMS_OUTPUT.PUT_LINE('ROW COUNT CHECK: FAIL');
    END IF;

    IF v_stg_attr = v_fact_attr AND v_fact_attr = v_view_attr THEN
        DBMS_OUTPUT.PUT_LINE('ATTRITION SUM CHECK: PASS');
    ELSE
        DBMS_OUTPUT.PUT_LINE('ATTRITION SUM CHECK: FAIL');
    END IF;
END;
/
