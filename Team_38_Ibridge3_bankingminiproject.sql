select * from cust_register;

INSERT INTO cust_register VALUES (10001, 'Srinivas Rajan', '9778890234', 'srinivas.rajan@gmail.com', NULL, SYSDATE);

INSERT INTO cust_register VALUES (10002, 'Sabitha D', '9789334773', 'sabitha@gmail.com', NULL, SYSDATE);

INSERT INTO cust_register VALUES (10003, 'Ramesh Kumar', '9123456780', 'ramesh.kumar@yahoo.com', NULL, SYSDATE);

INSERT INTO cust_register VALUES (10004, 'Anita Sharma', '9012345678', 'anita.sharma@outlook.com', NULL, SYSDATE);

INSERT INTO cust_register VALUES (10005, 'Karthik Reddy', '9898989898', 'karthik.reddy@gmail.com', NULL, SYSDATE);

SELECT 1 FROM dual;

INSERT INTO cust_register VALUES (20001, 'Srinivas Rajan', '9778890234', 'srinivas.rajan@gmail.com', NULL, SYSDATE);

INSERT INTO cust_register VALUES (20002, 'Sabitha D', '9789334773', 'sabitha@gmail.com', NULL, SYSDATE);

INSERT INTO cust_register VALUES (20006, 'Neha Kapoor', '9988776655', 'neha.kapoor@gmail.com', NULL, SYSDATE);

INSERT INTO cust_register VALUES (20007, 'Vikram Iyer', '9090909090', 'vikram.iyer@yahoo.com', NULL, SYSDATE);

INSERT INTO cust_register VALUES (20008, 'Pooja Nair', '9345678123', 'pooja.nair@outlook.com', NULL, SYSDATE);

UPDATE cust_register
SET pwd = TRIM(
    SUBSTR(mobile,1,4) ||
    SUBSTR(email, INSTR(email,'@')-4, 4)
);

COMMIT;

select * from cust_register;

INSERT INTO cust_register VALUES (30001, 'Amit Shah', '8888777766', 'amit.shah@gmail.com', NULL, SYSDATE);

INSERT INTO cust_register VALUES (30002, 'Kiran Rao', '9999666655', 'kiran.rao@yahoo.com', NULL, SYSDATE);

INSERT INTO cust_register VALUES (30003, 'Deepak Kumar', '7777666655', 'deepak.kumar@outlook.com', NULL, SYSDATE);

COMMIT;

UPDATE cust_register
SET pwd = TRIM(
    SUBSTR(mobile,1,4) ||
    SUBSTR(email, INSTR(email,'@')-4, 4)
);

COMMIT;

select * from cust_register;
