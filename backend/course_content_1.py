"""Course topics 1 to 10: rich lessons, step-by-step 3D steps, examples, activities, and 5-question quizzes."""
from __future__ import annotations

TOPICS_1_TO_10 = [
    {
        "id": 1,
        "slug": "intro-to-sql",
        "title": "Introduction to SQL",
        "level": "Beginner",
        "duration_minutes": 15,
        "scene_type": "intro_sql",
        "tagline": "How your queries communicate with a relational database engine.",
        "summary": "SQL (Structured Query Language) is the universal language for storing, querying, updating, and managing data inside relational databases like MySQL, PostgreSQL, and SQLite. Instead of telling the computer *how* to loop over files, you declaratively describe *what* data you want.",
        "steps": [
            {
                "title": "1. Client Sends SQL Query",
                "description": "Your application sends a readable SQL command such as `SELECT * FROM employees;` to the database server."
            },
            {
                "title": "2. Parser & Optimizer Plan",
                "description": "The SQL engine checks syntax, validates table names, and builds the fastest execution plan."
            },
            {
                "title": "3. Storage Engine Scans Tables",
                "description": "The database reads structured tables organized into rows (records) and columns (attributes)."
            },
            {
                "title": "4. Result Set Returned",
                "description": "The matching rows flow back to your application as a clean tabular result set."
            }
        ],
        "key_concepts": [
            "DDL (Data Definition): CREATE, ALTER, DROP define table structures.",
            "DML (Data Manipulation): SELECT, INSERT, UPDATE, DELETE manage rows.",
            "DCL (Data Control): GRANT and REVOKE control permissions.",
            "TCL (Transaction Control): COMMIT and ROLLBACK guarantee reliability."
        ],
        "examples": [
            {
                "title": "See all available tables",
                "description": "Inspect the tables in our live SQL Vision practice database.",
                "sql": "SHOW TABLES;"
            },
            {
                "title": "Your first SELECT query",
                "description": "Retrieve the first 5 employees from the company directory.",
                "sql": "SELECT emp_id, full_name, job_title\nFROM employees\nLIMIT 5;"
            }
        ],
        "activity": {
            "title": "Send Your First Query",
            "prompt": "Query all rows from the `departments` table to see every department name and city.",
            "hint": "Use `SELECT * FROM departments;` in the practice box below.",
            "solution_sql": "SELECT * FROM departments;"
        },
        "quiz": [
            {
                "id": 1,
                "question": "What does SQL stand for?",
                "options": ["Structured Query Language", "System Query Logic", "Sequential Queue Language", "Standard Question Link"],
                "answer_index": 0,
                "explanation": "SQL stands for Structured Query Language, designed for managing relational databases."
            },
            {
                "id": 2,
                "question": "Which sub-language includes `SELECT`, `INSERT`, `UPDATE`, and `DELETE`?",
                "options": ["DDL", "DML", "DCL", "TCL"],
                "answer_index": 1,
                "explanation": "Data Manipulation Language (DML) commands query and modify data inside tables."
            },
            {
                "id": 3,
                "question": "SQL is primarily a ____ language because you describe what data you want, not how to loop for it.",
                "options": ["Procedural", "Declarative", "Markup", "Assembly"],
                "answer_index": 1,
                "explanation": "In SQL, you declare the desired result and the query optimizer chooses how to retrieve it."
            },
            {
                "id": 4,
                "question": "Which of the following is NOT a relational database management system (RDBMS)?",
                "options": ["MySQL", "PostgreSQL", "SQLite", "HTML"],
                "answer_index": 3,
                "explanation": "HTML is a markup language for web pages; MySQL, PostgreSQL, and SQLite are RDBMSs."
            },
            {
                "id": 5,
                "question": "Which SQL command category is used to create or alter table structures?",
                "options": ["DDL (Data Definition Language)", "DML (Data Manipulation Language)", "DCL (Data Control Language)", "TCL (Transaction Control Language)"],
                "answer_index": 0,
                "explanation": "DDL commands like `CREATE`, `ALTER`, and `DROP` define and change database schemas."
            }
        ]
    },
    {
        "id": 2,
        "slug": "database-and-tables",
        "title": "Database and Tables",
        "level": "Beginner",
        "duration_minutes": 18,
        "scene_type": "database_tables",
        "tagline": "Visualize how a database acts as a vault containing structured row-and-column tables.",
        "summary": "A relational database is an organized container holding one or more tables. Each table represents an entity (like `employees`, `departments`, or `orders`) where every **column** stores one attribute and every **row** represents one complete record.",
        "steps": [
            {
                "title": "1. Database Container",
                "description": "A database groups related tables under a single namespace (for example, `sql_vision`)."
            },
            {
                "title": "2. Table Schema (Columns)",
                "description": "Columns define the blueprint: `emp_id`, `full_name`, `dept_id`, `salary`."
            },
            {
                "title": "3. Table Rows (Records)",
                "description": "Each horizontal row stores a concrete entity such as Aarav Sharma or Priya Nair."
            },
            {
                "title": "4. Relational Links",
                "description": "Multiple tables live side-by-side in the same database and connect through shared key columns."
            }
        ],
        "key_concepts": [
            "A **Database** contains tables, views, indexes, and constraints.",
            "A **Table** (relation) stores rows (tuples) and columns (attributes).",
            "A **Schema** is the formal blueprint of table names, columns, and types.",
            "Use `DESCRIBE table_name;` in MySQL to inspect a table's columns."
        ],
        "examples": [
            {
                "title": "Inspect table structure",
                "description": "View column names, types, and primary key info for `employees`.",
                "sql": "DESCRIBE employees;"
            },
            {
                "title": "Browse departments table",
                "description": "Check all rows stored in `departments`.",
                "sql": "SELECT dept_id, dept_name, location, budget\nFROM departments;"
            }
        ],
        "activity": {
            "title": "Explore the Customers Table",
            "prompt": "Inspect the `customers` table columns and then select all rows from `customers`.",
            "hint": "Run `DESCRIBE customers;` first, then `SELECT * FROM customers;`.",
            "solution_sql": "SELECT * FROM customers;"
        },
        "quiz": [
            {
                "id": 1,
                "question": "In a relational table, what does a single row represent?",
                "options": ["A single column data type", "A complete record (entity instance)", "A database server", "An SQL keyword"],
                "answer_index": 1,
                "explanation": "Each row (tuple) holds all attribute values for one entity, such as one employee."
            },
            {
                "id": 2,
                "question": "What does a column in a table represent?",
                "options": ["A backup file", "An attribute/field shared by every row", "A query execution plan", "A user password"],
                "answer_index": 1,
                "explanation": "Columns define the fields/attributes (like `full_name` or `salary`) for every record."
            },
            {
                "id": 3,
                "question": "Which statement creates a brand-new database named `school`?",
                "options": ["NEW DATABASE school;", "MAKE DB school;", "CREATE DATABASE school;", "ADD SCHEMA school;"],
                "answer_index": 2,
                "explanation": "`CREATE DATABASE school;` creates a new database container in SQL."
            },
            {
                "id": 4,
                "question": "Which command shows the column structure of an existing table in MySQL?",
                "options": ["DESCRIBE employees;", "LIST employees;", "READ COLUMNS employees;", "OPEN employees;"],
                "answer_index": 0,
                "explanation": "`DESCRIBE table_name;` (or `DESC`) displays each column's name, type, nullability, and key."
            },
            {
                "id": 5,
                "question": "What is a database schema?",
                "options": ["The login password", "The structural blueprint of tables, columns, and relationships", "A temporary query output", "A network cable"],
                "answer_index": 1,
                "explanation": "A schema defines how data is organized into tables, columns, data types, and constraints."
            }
        ]
    },
    {
        "id": 3,
        "slug": "sql-data-types",
        "title": "SQL Data Types",
        "level": "Beginner",
        "duration_minutes": 16,
        "scene_type": "data_types",
        "tagline": "Every column holds a strongly-typed slot—integers, decimals, strings, dates, and booleans.",
        "summary": "Data types tell the database what kind of value each column can hold and how much space to allocate. Choosing the right type saves disk space, prevents invalid data, and speeds up queries and comparisons.",
        "steps": [
            {
                "title": "1. Numeric Types",
                "description": "`INT` stores whole numbers (`emp_id`), while `DECIMAL(10,2)` stores exact money values (`salary`)."
            },
            {
                "title": "2. String Types",
                "description": "`CHAR(n)` is fixed-length; `VARCHAR(n)` stores variable-length text like `full_name` and `email`."
            },
            {
                "title": "3. Date & Time Types",
                "description": "`DATE` (`2024-02-05`), `TIME`, and `TIMESTAMP` let you sort, filter, and calculate time differences."
            },
            {
                "title": "4. Boolean & Special Types",
                "description": "`BOOLEAN` (TINYINT(1) in MySQL) tracks true/false flags; `NULL` represents a missing value."
            }
        ],
        "key_concepts": [
            "Always prefer `DECIMAL` over `FLOAT` for currency to avoid rounding drift.",
            "`VARCHAR(100)` saves only the characters stored plus a tiny length prefix.",
            "Dates follow ISO format `YYYY-MM-DD` for reliable sorting.",
            "`NULL` is not zero or an empty string—it means unknown/missing."
        ],
        "examples": [
            {
                "title": "Check column types in orders",
                "description": "See how `order_id`, `order_date`, `amount`, and `status` are typed.",
                "sql": "DESCRIBE orders;"
            },
            {
                "title": "Work with numeric & date columns",
                "description": "Compute a 10% tax column from `amount` alongside `order_date`.",
                "sql": "SELECT order_id, order_date, amount, ROUND(amount * 0.10, 2) AS tax\nFROM orders\nLIMIT 6;"
            }
        ],
        "activity": {
            "title": "Format Money & Dates",
            "prompt": "Select `full_name`, `salary`, `hire_date`, and a new column `annual_bonus` equal to 15% of `salary` from `employees`.",
            "hint": "Multiply `salary * 0.15` and alias it with `AS annual_bonus`.",
            "solution_sql": "SELECT full_name, salary, hire_date, ROUND(salary * 0.15, 2) AS annual_bonus FROM employees;"
        },
        "quiz": [
            {
                "id": 1,
                "question": "Which data type is BEST for storing exact monetary amounts like product prices?",
                "options": ["VARCHAR(20)", "DECIMAL(10,2)", "BOOLEAN", "FLOAT"],
                "answer_index": 1,
                "explanation": "`DECIMAL(10,2)` stores exact fixed-point decimals, avoiding binary floating-point rounding bugs."
            },
            {
                "id": 2,
                "question": "What is the key difference between `CHAR(10)` and `VARCHAR(10)`?",
                "options": ["CHAR holds numbers only", "VARCHAR is variable-length; CHAR pads to a fixed length of 10", "CHAR cannot store letters", "There is no difference"],
                "answer_index": 1,
                "explanation": "`CHAR(10)` always reserves 10 characters; `VARCHAR(10)` uses only the needed character length."
            },
            {
                "id": 3,
                "question": "Which SQL data type stores a calendar date without time of day?",
                "options": ["DATE", "INT", "TEXT", "BLOB"],
                "answer_index": 0,
                "explanation": "`DATE` stores values in `YYYY-MM-DD` format without a time component."
            },
            {
                "id": 4,
                "question": "What does `NULL` represent in a relational database?",
                "options": ["The number 0", "An empty string ''", "A missing or unknown value", "The word 'false'"],
                "answer_index": 2,
                "explanation": "`NULL` denotes the absence of a value—it is distinct from 0 or an empty string."
            },
            {
                "id": 5,
                "question": "In MySQL, `BOOLEAN` is internally mapped to which numeric type?",
                "options": ["DOUBLE", "TINYINT(1)", "BIGINT", "DECIMAL(1,0)"],
                "answer_index": 1,
                "explanation": "MySQL aliases `BOOLEAN` to `TINYINT(1)`, storing `0` for false and `1` for true."
            }
        ]
    },
    {
        "id": 4,
        "slug": "select-statement",
        "title": "SELECT Statement",
        "level": "Beginner",
        "duration_minutes": 18,
        "scene_type": "select_statement",
        "tagline": "Watch selected column beams rise vertically out of a full 3D table.",
        "summary": "The `SELECT` statement is the heart of SQL querying. It chooses *which columns* (or calculated expressions) to project from a table specified in the `FROM` clause, and lets you rename outputs cleanly with `AS` aliases.",
        "steps": [
            {
                "title": "1. Start with FROM Table",
                "description": "The database locates the full `employees` table with all 8 columns."
            },
            {
                "title": "2. Choose Target Columns",
                "description": "Instead of `*`, listing `full_name, job_title, salary` highlights only those vertical beams."
            },
            {
                "title": "3. Compute Expressions & Aliases",
                "description": "You can transform columns on the fly, e.g., `salary / 12 AS monthly_pay`."
            },
            {
                "title": "4. Projected Result Table",
                "description": "Only the selected columns assemble into the returned result grid."
            }
        ],
        "key_concepts": [
            "Prefer explicit column names over `SELECT *` in production code.",
            "Use `AS` to give readable aliases to columns and expressions.",
            "`LIMIT N` caps the number of rows returned for quick inspection.",
            "SQL keywords are case-insensitive, but UPPERCASE is standard style."
        ],
        "examples": [
            {
                "title": "Select specific columns",
                "description": "Project only name, role, and salary from `employees`.",
                "sql": "SELECT full_name, job_title, salary\nFROM employees;"
            },
            {
                "title": "Calculated column with alias",
                "description": "Calculate each employee's monthly compensation.",
                "sql": "SELECT full_name, salary, ROUND(salary / 12, 2) AS monthly_salary\nFROM employees;"
            }
        ],
        "activity": {
            "title": "Project Customer Contact Summary",
            "prompt": "Select `company_name` (aliased as `company`), `city`, and `segment` from the `customers` table.",
            "hint": "Use `SELECT company_name AS company, city, segment FROM customers;`",
            "solution_sql": "SELECT company_name AS company, city, segment FROM customers;"
        },
        "quiz": [
            {
                "id": 1,
                "question": "What does the asterisk `*` mean in `SELECT * FROM employees;`?",
                "options": ["Multiply all salaries", "Select all columns from the table", "Sort rows alphabetically", "Delete duplicate rows"],
                "answer_index": 1,
                "explanation": "`*` is a wildcard representing every column defined in the table."
            },
            {
                "id": 2,
                "question": "Which keyword renames a column in the output of a SELECT query?",
                "options": ["RENAME", "CALL", "AS", "TO"],
                "answer_index": 2,
                "explanation": "`AS` creates a column alias, e.g., `salary * 12 AS annual_pay`."
            },
            {
                "id": 3,
                "question": "Which clause specifies the table from which to read data?",
                "options": ["TABLE", "SOURCE", "FROM", "IN"],
                "answer_index": 2,
                "explanation": "The `FROM` clause identifies the target table or view."
            },
            {
                "id": 4,
                "question": "Which query returns only the first 5 rows from `orders`?",
                "options": ["SELECT * FROM orders LIMIT 5;", "SELECT 5 FROM orders;", "SELECT * FROM orders COUNT 5;", "FIRST 5 SELECT * FROM orders;"],
                "answer_index": 0,
                "explanation": "`LIMIT 5` restricts the output to at most 5 rows."
            },
            {
                "id": 5,
                "question": "Why is listing explicit columns generally preferred over `SELECT *` in production apps?",
                "options": ["It disables indexes", "It reduces network/memory overhead and avoids unexpected columns", "SELECT * is illegal in MySQL", "It skips authentication"],
                "answer_index": 1,
                "explanation": "Explicit column lists transfer less data, allow covering indexes, and keep app code stable when tables evolve."
            }
        ]
    },
    {
        "id": 5,
        "slug": "where-clause",
        "title": "WHERE Clause",
        "level": "Beginner",
        "duration_minutes": 20,
        "scene_type": "where_clause",
        "tagline": "Filter individual row slices through a glowing 3D laser gate.",
        "summary": "The `WHERE` clause acts as a row-level filter: every row is tested against your condition (`=`, `>`, `<`, `AND`, `OR`, `IN`, `BETWEEN`, `LIKE`, `IS NULL`). Only rows that evaluate to **TRUE** pass through to the result.",
        "steps": [
            {
                "title": "1. All Rows Approach the Gate",
                "description": "All 15 employee rows enter the evaluation pipeline from `FROM employees`."
            },
            {
                "title": "2. Evaluate Predicate",
                "description": "Each row is checked against `WHERE salary >= 100000 AND dept_id IN (1, 2)`."
            },
            {
                "title": "3. Reject Non-Matching Rows",
                "description": "Rows returning FALSE or UNKNOWN fade and drop away before output."
            },
            {
                "title": "4. Passing Rows Advance",
                "description": "Only qualifying high-salary Engineering & Data Science rows glow emerald and advance."
            }
        ],
        "key_concepts": [
            "Comparison operators: `=`, `!=` (or `<>`), `<`, `>`, `<=`, `>=`.",
            "Logical operators: `AND`, `OR`, `NOT` (use parentheses when mixing `AND` and `OR`).",
            "`BETWEEN a AND b` is inclusive of both endpoints.",
            "Always test NULLs with `IS NULL` or `IS NOT NULL`, never `= NULL`."
        ],
        "examples": [
            {
                "title": "Filter by salary and department",
                "description": "Find employees earning at least 100,000 in Engineering (1) or Data Science (2).",
                "sql": "SELECT full_name, dept_id, job_title, salary\nFROM employees\nWHERE salary >= 100000 AND dept_id IN (1, 2);"
            },
            {
                "title": "Pattern matching with LIKE",
                "description": "Find employees whose role includes 'Engineer'.",
                "sql": "SELECT full_name, job_title, salary\nFROM employees\nWHERE job_title LIKE '%Engineer%';"
            }
        ],
        "activity": {
            "title": "Find Top Completed Orders",
            "prompt": "Retrieve all orders from `orders` where `status` is `'Completed'` and `amount` is greater than `20000`.",
            "hint": "Combine both predicates with `AND` in your `WHERE` clause.",
            "solution_sql": "SELECT * FROM orders WHERE status = 'Completed' AND amount > 20000;"
        },
        "quiz": [
            {
                "id": 1,
                "question": "How should you check for employees who have NO manager (`manager_id` is empty)?",
                "options": ["WHERE manager_id = NULL", "WHERE manager_id IS NULL", "WHERE manager_id == ''", "WHERE manager_id ZERO"],
                "answer_index": 1,
                "explanation": "In SQL, `NULL = NULL` evaluates to UNKNOWN, so you must use `IS NULL`."
            },
            {
                "id": 2,
                "question": "Which operator checks whether a value matches a wildcard text pattern like `'A%'`?",
                "options": ["MATCHES", "LIKE", "SAME", "BETWEEN"],
                "answer_index": 1,
                "explanation": "`LIKE` uses `%` (zero or more chars) and `_` (single char) wildcards."
            },
            {
                "id": 3,
                "question": "In `WHERE salary BETWEEN 70000 AND 100000`, are 70000 and 100000 included?",
                "options": ["No, neither", "Only 70000", "Yes, both endpoints are inclusive", "Only 100000"],
                "answer_index": 2,
                "explanation": "`BETWEEN low AND high` is equivalent to `>= low AND <= high`."
            },
            {
                "id": 4,
                "question": "Which shorthand replaces `dept_id = 1 OR dept_id = 2 OR dept_id = 3`?",
                "options": ["dept_id IN (1, 2, 3)", "dept_id ANY (1, 2, 3)", "dept_id WITHIN 1..3", "dept_id HAS (1, 2, 3)"],
                "answer_index": 0,
                "explanation": "`IN (...)` cleanly checks membership against a list of values."
            },
            {
                "id": 5,
                "question": "Which logical operator has higher precedence if you omit parentheses?",
                "options": ["OR", "AND", "Both are equal", "Neither can be combined"],
                "answer_index": 1,
                "explanation": "`AND` binds tighter than `OR`, so always use parentheses for clarity when mixing them."
            }
        ]
    },
    {
        "id": 6,
        "slug": "order-by",
        "title": "ORDER BY",
        "level": "Beginner",
        "duration_minutes": 14,
        "scene_type": "order_by",
        "tagline": "Watch 3D value bars physically animate and sort into ascending or descending rank.",
        "summary": "Without `ORDER BY`, relational databases make no guarantee about row order. `ORDER BY` sorts the final result set by one or more columns in `ASC` (ascending, default) or `DESC` (descending) order.",
        "steps": [
            {
                "title": "1. Unsorted Rows",
                "description": "Rows arrive from storage in arbitrary insertion order with mixed bar heights."
            },
            {
                "title": "2. Choose Sort Key",
                "description": "Specify `ORDER BY salary DESC` to compare every row by its salary value."
            },
            {
                "title": "3. Animate Swap & Rank",
                "description": "Higher bars glide to the front while smaller bars move toward the back."
            },
            {
                "title": "4. Multi-Column Tie-Break",
                "description": "Add a secondary column like `ORDER BY dept_id ASC, salary DESC` to resolve ties cleanly."
            }
        ],
        "key_concepts": [
            "`ASC` is the default direction (smallest to largest, A to Z, oldest to newest).",
            "`DESC` reverses the order (largest to smallest, Z to A, newest to oldest).",
            "You can combine `ORDER BY` with `LIMIT` to find Top-N records.",
            "`ORDER BY` executes near the end of query evaluation, so column aliases are valid."
        ],
        "examples": [
            {
                "title": "Top 5 highest-paid employees",
                "description": "Sort by salary descending and take the top 5.",
                "sql": "SELECT full_name, job_title, salary\nFROM employees\nORDER BY salary DESC\nLIMIT 5;"
            },
            {
                "title": "Multi-column sorting",
                "description": "Group visually by department ascending, then highest salary first.",
                "sql": "SELECT dept_id, full_name, salary\nFROM employees\nORDER BY dept_id ASC, salary DESC;"
            }
        ],
        "activity": {
            "title": "Find the 3 Largest Orders",
            "prompt": "Display `order_id`, `product`, `order_date`, and `amount` for the 3 largest orders in `orders`.",
            "hint": "Use `ORDER BY amount DESC LIMIT 3;`",
            "solution_sql": "SELECT order_id, product, order_date, amount FROM orders ORDER BY amount DESC LIMIT 3;"
        },
        "quiz": [
            {
                "id": 1,
                "question": "What is the default sort direction of `ORDER BY` when neither ASC nor DESC is given?",
                "options": ["DESC", "ASC", "Random", "Primary key reverse"],
                "answer_index": 1,
                "explanation": "If omitted, `ORDER BY` sorts in ascending (`ASC`) order."
            },
            {
                "id": 2,
                "question": "Which query returns the newest 3 orders first?",
                "options": ["SELECT * FROM orders ORDER BY order_date ASC LIMIT 3;", "SELECT * FROM orders ORDER BY order_date DESC LIMIT 3;", "SELECT * FROM orders LIMIT 3 ORDER BY order_date DESC;", "SELECT TOP DESC 3 FROM orders;"],
                "answer_index": 1,
                "explanation": "`ORDER BY order_date DESC` puts the most recent dates first, and `LIMIT 3` comes after `ORDER BY`."
            },
            {
                "id": 3,
                "question": "In `ORDER BY dept_id ASC, salary DESC`, when is `salary DESC` applied?",
                "options": ["Always before dept_id", "Only to break ties among rows with the same dept_id", "It is ignored", "Only for NULL salaries"],
                "answer_index": 1,
                "explanation": "Secondary sort columns order rows that have equal values in the earlier sort column(s)."
            },
            {
                "id": 4,
                "question": "Can you use a SELECT column alias inside `ORDER BY`?",
                "options": ["Yes, because ORDER BY runs after SELECT projection", "No, never", "Only with GROUP BY", "Only for strings"],
                "answer_index": 0,
                "explanation": "SQL evaluates `ORDER BY` after `SELECT`, so aliases defined in `SELECT` are valid there."
            },
            {
                "id": 5,
                "question": "What happens to row ordering if you omit `ORDER BY`?",
                "options": ["Rows are always alphabetical", "Row order is not guaranteed", "Rows are reversed", "Query fails"],
                "answer_index": 1,
                "explanation": "Relational sets have no inherent order; always specify `ORDER BY` when sequence matters."
            }
        ]
    },
    {
        "id": 7,
        "slug": "distinct",
        "title": "DISTINCT",
        "level": "Beginner",
        "duration_minutes": 14,
        "scene_type": "distinct",
        "tagline": "See duplicate 3D tokens merge into crisp, unique spheres.",
        "summary": "Real tables often repeat values across rows—multiple customers live in Bengaluru, or many orders share status `'Completed'`. `SELECT DISTINCT` collapses duplicate rows so every value (or combination of values) appears exactly once.",
        "steps": [
            {
                "title": "1. Raw Column Stream",
                "description": "Every row outputs its value, producing repeated colored tokens like `Bengaluru`, `Mumbai`, `Bengaluru`."
            },
            {
                "title": "2. Detect Duplicate Keys",
                "description": "The engine hashes or sorts values to detect identical entries sitting in the stream."
            },
            {
                "title": "3. Collapse Duplicates",
                "description": "Matching duplicate cubes magnetically slide together and merge into a single crystal sphere."
            },
            {
                "title": "4. Unique Result Set",
                "description": "Only distinct values remain—ideal for dropdown lists and `COUNT(DISTINCT col)` metrics."
            }
        ],
        "key_concepts": [
            "`DISTINCT` applies to the **entire row combination** of all selected columns.",
            "`COUNT(DISTINCT col)` counts how many unique non-NULL values exist.",
            "In `DISTINCT`, multiple `NULL` values are treated as one single NULL entry.",
            "Don't overuse `DISTINCT` to hide accidental duplicate joins—fix the JOIN condition instead."
        ],
        "examples": [
            {
                "title": "Unique customer cities",
                "description": "List every distinct city where we have customers.",
                "sql": "SELECT DISTINCT city\nFROM customers\nORDER BY city;"
            },
            {
                "title": "Count unique order statuses",
                "description": "Combine DISTINCT with COUNT to measure variety.",
                "sql": "SELECT COUNT(DISTINCT product) AS unique_products,\n       COUNT(DISTINCT status) AS unique_statuses\nFROM orders;"
            }
        ],
        "activity": {
            "title": "Find Unique Department-City Pairs",
            "prompt": "Return all unique `segment` and `city` combinations from `customers`, ordered by `segment`.",
            "hint": "Use `SELECT DISTINCT segment, city FROM customers ORDER BY segment;`",
            "solution_sql": "SELECT DISTINCT segment, city FROM customers ORDER BY segment;"
        },
        "quiz": [
            {
                "id": 1,
                "question": "Where does the `DISTINCT` keyword appear in a SELECT query?",
                "options": ["After FROM", "Immediately after SELECT", "At the very end", "Inside WHERE"],
                "answer_index": 1,
                "explanation": "Syntax is `SELECT DISTINCT col1, col2 FROM table_name;`."
            },
            {
                "id": 2,
                "question": "If you write `SELECT DISTINCT city, segment FROM customers;`, uniqueness is checked on:",
                "options": ["Only city", "Only segment", "The combination of (city, segment)", "The primary key"],
                "answer_index": 2,
                "explanation": "`DISTINCT` deduplicates based on the tuple of all selected columns together."
            },
            {
                "id": 3,
                "question": "How does `COUNT(DISTINCT dept_id)` differ from `COUNT(dept_id)`?",
                "options": ["No difference", "It counts only unique non-NULL department IDs", "It counts NULLs twice", "It sums the IDs"],
                "answer_index": 1,
                "explanation": "`COUNT(DISTINCT dept_id)` ignores duplicates so each department ID is counted once."
            },
            {
                "id": 4,
                "question": "How many rows does `DISTINCT` return if a column contains three `NULL` values and two `'Active'` values?",
                "options": ["5", "4", "2", "1"],
                "answer_index": 2,
                "explanation": "`DISTINCT` treats all NULLs as equal for deduplication, returning one NULL and one `'Active'`."
            },
            {
                "id": 5,
                "question": "If a JOIN produces accidental duplicate rows, what is the BEST fix?",
                "options": ["Always wrap everything in SELECT DISTINCT", "Inspect and correct the JOIN key condition", "Delete rows from the source table", "Use ORDER BY"],
                "answer_index": 1,
                "explanation": "Fixing the root JOIN predicate preserves accuracy and avoids expensive unnecessary deduplication."
            }
        ]
    },
    {
        "id": 8,
        "slug": "aggregate-functions",
        "title": "Aggregate Functions",
        "level": "Intermediate",
        "duration_minutes": 20,
        "scene_type": "aggregate_functions",
        "tagline": "Watch many row blocks funnel into a single 3D summary prism: COUNT, SUM, AVG, MIN, MAX.",
        "summary": "Aggregate functions summarize multiple rows into a single meaningful statistic. They power KPI cards, revenue totals, salary averages, and high/low benchmarks across any dataset.",
        "steps": [
            {
                "title": "1. Input Column Values",
                "description": "All 15 employee salaries (or order amounts) float above the aggregation funnel."
            },
            {
                "title": "2. Funnel & Accumulate",
                "description": "Values drop into the engine simultaneously: counting rows, summing amounts, tracking min & max."
            },
            {
                "title": "3. Compute Summary Stats",
                "description": "`COUNT(*)`, `SUM(salary)`, `AVG(salary)`, `MIN(salary)`, `MAX(salary)` materialize as glowing KPI pillars."
            },
            {
                "title": "4. Single Output Row",
                "description": "Without `GROUP BY`, aggregates collapse the entire table down to one summary row."
            }
        ],
        "key_concepts": [
            "`COUNT(*)` counts all rows; `COUNT(column)` skips `NULL` values.",
            "`SUM(col)` adds numeric values; `AVG(col)` computes mean of non-NULL values.",
            "`MIN(col)` and `MAX(col)` work on numbers, dates, AND strings.",
            "Aggregate functions cannot be placed directly inside a `WHERE` clause."
        ],
        "examples": [
            {
                "title": "Company payroll KPIs",
                "description": "Summarize headcount, total payroll, average, min, and max salary.",
                "sql": "SELECT COUNT(*) AS employees,\n       SUM(salary) AS total_payroll,\n       ROUND(AVG(salary), 2) AS avg_salary,\n       MIN(salary) AS min_salary,\n       MAX(salary) AS max_salary\nFROM employees;"
            },
            {
                "title": "Completed order revenue",
                "description": "Combine WHERE with SUM to calculate revenue from completed orders.",
                "sql": "SELECT COUNT(*) AS completed_orders,\n       SUM(amount) AS total_revenue,\n       ROUND(AVG(amount), 2) AS avg_order\nFROM orders\nWHERE status = 'Completed';"
            }
        ],
        "activity": {
            "title": "Measure Project Budgets",
            "prompt": "Find the total number of projects, total combined budget, smallest budget, and largest budget from `projects`.",
            "hint": "Use `COUNT(*)`, `SUM(budget)`, `MIN(budget)`, and `MAX(budget)`.",
            "solution_sql": "SELECT COUNT(*) AS project_count, SUM(budget) AS total_budget, MIN(budget) AS min_budget, MAX(budget) AS max_budget FROM projects;"
        },
        "quiz": [
            {
                "id": 1,
                "question": "Which function ignores NULL values when counting non-empty entries in `manager_id`?",
                "options": ["COUNT(*)", "COUNT(manager_id)", "SUM(manager_id)", "TOTAL(manager_id)"],
                "answer_index": 1,
                "explanation": "`COUNT(column)` skips NULLs, whereas `COUNT(*)` counts every row."
            },
            {
                "id": 2,
                "question": "Which aggregate works on numeric, date, AND text columns?",
                "options": ["SUM()", "AVG()", "MIN() and MAX()", "STDDEV()"],
                "answer_index": 2,
                "explanation": "`MIN()` and `MAX()` find the lowest/highest value for any orderable type, including dates and strings."
            },
            {
                "id": 3,
                "question": "Why does `SELECT full_name FROM employees WHERE salary > AVG(salary);` fail?",
                "options": ["AVG() does not exist", "Aggregate functions cannot be used directly in WHERE", "Missing semicolon", "Salary is text"],
                "answer_index": 1,
                "explanation": "Use a subquery (`WHERE salary > (SELECT AVG(salary) FROM employees)`) because `WHERE` runs per row before aggregation."
            },
            {
                "id": 4,
                "question": "How does `AVG(bonus)` handle rows where `bonus` is `NULL`?",
                "options": ["Treats NULL as 0", "Ignores NULL rows from both numerator and denominator", "Returns NULL for the whole table", "Throws an error"],
                "answer_index": 1,
                "explanation": "SQL averages only non-NULL values unless you explicitly convert NULLs with `COALESCE(bonus, 0)`."
            },
            {
                "id": 5,
                "question": "How many rows are returned by `SELECT SUM(amount) FROM orders;` (assuming non-empty table, no GROUP BY)?",
                "options": ["1 row", "Same as number of orders", "0 rows", "2 rows"],
                "answer_index": 0,
                "explanation": "An aggregate without `GROUP BY` collapses the entire table into exactly one summary row."
            }
        ]
    },
    {
        "id": 9,
        "slug": "group-by",
        "title": "GROUP BY",
        "level": "Intermediate",
        "duration_minutes": 22,
        "scene_type": "group_by",
        "tagline": "Cluster rows into color-coded 3D buckets and compute aggregates per bucket.",
        "summary": "`GROUP BY` splits rows into separate buckets sharing the same column value (like `dept_id` or `status`), and then applies aggregate functions independently inside every bucket.",
        "steps": [
            {
                "title": "1. Mixed Table Rows",
                "description": "Employees from departments 1, 2, 3, 4, 5, 6 sit interleaved in the original table."
            },
            {
                "title": "2. Partition into Buckets",
                "description": "Rows physically fly into separate color-coded 3D islands—one bucket per `dept_id`."
            },
            {
                "title": "3. Aggregate Each Bucket",
                "description": "Inside each island, `COUNT(*)` and `AVG(salary)` calculate independently."
            },
            {
                "title": "4. Output One Row Per Group",
                "description": "Each department bucket emits one clean summary row."
            }
        ],
        "key_concepts": [
            "Every non-aggregated column in `SELECT` must appear in `GROUP BY`.",
            "You can group by multiple columns, e.g., `GROUP BY dept_id, job_title`.",
            "`WHERE` filters rows *before* grouping happens.",
            "`GROUP BY` is often paired with `ORDER BY` to rank the top groups."
        ],
        "examples": [
            {
                "title": "Headcount & avg salary per department",
                "description": "Group employees by `dept_id` and compute team metrics.",
                "sql": "SELECT dept_id,\n       COUNT(*) AS headcount,\n       ROUND(AVG(salary), 2) AS avg_salary,\n       MAX(salary) AS top_salary\nFROM employees\nGROUP BY dept_id\nORDER BY avg_salary DESC;"
            },
            {
                "title": "Order revenue by status",
                "description": "Break down order count and total amount per status.",
                "sql": "SELECT status,\n       COUNT(*) AS order_count,\n       SUM(amount) AS total_amount\nFROM orders\nGROUP BY status;"
            }
        ],
        "activity": {
            "title": "Product Revenue Breakdown",
            "prompt": "Group `orders` by `product` to show `COUNT(*)` as `orders_sold` and `SUM(amount)` as `revenue`, sorted by highest revenue.",
            "hint": "Use `GROUP BY product ORDER BY revenue DESC`.",
            "solution_sql": "SELECT product, COUNT(*) AS orders_sold, SUM(amount) AS revenue FROM orders GROUP BY product ORDER BY revenue DESC;"
        },
        "quiz": [
            {
                "id": 1,
                "question": "If you select `dept_id, job_title, COUNT(*)`, what must appear in `GROUP BY`?",
                "options": ["Only dept_id", "Only COUNT(*)", "Both dept_id and job_title", "Nothing"],
                "answer_index": 2,
                "explanation": "Every non-aggregated column in the SELECT list must be included in `GROUP BY` (in strict SQL mode)."
            },
            {
                "id": 2,
                "question": "Which executes FIRST during query evaluation?",
                "options": ["GROUP BY", "WHERE", "ORDER BY", "SELECT"],
                "answer_index": 1,
                "explanation": "`WHERE` filters individual rows before `GROUP BY` forms groups."
            },
            {
                "id": 3,
                "question": "How many rows are returned if `orders` has 3 distinct statuses and you run `GROUP BY status`?",
                "options": ["1", "3", "16", "0"],
                "answer_index": 1,
                "explanation": "`GROUP BY` produces one output row for each unique group key."
            },
            {
                "id": 4,
                "question": "Which clause organizes rows into buckets based on shared column values?",
                "options": ["ORDER BY", "GROUP BY", "DISTINCT BY", "SORT BY"],
                "answer_index": 1,
                "explanation": "`GROUP BY` clusters rows sharing equal key values so aggregates run per group."
            },
            {
                "id": 5,
                "question": "Can you combine `WHERE` and `GROUP BY` in the same query?",
                "options": ["No, they are mutually exclusive", "Yes—WHERE filters rows first, then GROUP BY aggregates the survivors", "Only in views", "Only with DISTINCT"],
                "answer_index": 1,
                "explanation": "Filtering before grouping (e.g., `WHERE status = 'Completed' GROUP BY product`) is a core SQL pattern."
            }
        ]
    },
    {
        "id": 10,
        "slug": "having-clause",
        "title": "HAVING Clause",
        "level": "Intermediate",
        "duration_minutes": 18,
        "scene_type": "having_clause",
        "tagline": "Filter *entire grouped buckets* after aggregation through the second 3D gate.",
        "summary": "Students often confuse `WHERE` and `HAVING`. Remember this golden rule: **`WHERE` filters individual rows BEFORE grouping; `HAVING` filters whole groups AFTER `GROUP BY` and aggregate calculations.**",
        "steps": [
            {
                "title": "1. Stage 1 — WHERE Gate",
                "description": "Individual rows pass the first filter (e.g., `WHERE salary >= 60000`)."
            },
            {
                "title": "2. Stage 2 — GROUP BY Buckets",
                "description": "Surviving rows cluster into department groups and calculate `COUNT(*)` and `AVG(salary)`."
            },
            {
                "title": "3. Stage 3 — HAVING Gate",
                "description": "The second glowing gate tests each *bucket* (e.g., `HAVING COUNT(*) >= 3`)."
            },
            {
                "title": "4. Qualifying Groups Return",
                "description": "Small groups drop away; only departments meeting the aggregate threshold remain."
            }
        ],
        "key_concepts": [
            "Logical order: `FROM -> WHERE -> GROUP BY -> HAVING -> SELECT -> ORDER BY`.",
            "`HAVING` can reference aggregate functions like `HAVING SUM(amount) > 50000`.",
            "Put row-level filters in `WHERE` (not `HAVING`) so the database does less work.",
            "You can use both `WHERE` and `HAVING` together in one query."
        ],
        "examples": [
            {
                "title": "Departments with 3 or more employees",
                "description": "Keep only larger teams after grouping by `dept_id`.",
                "sql": "SELECT dept_id,\n       COUNT(*) AS headcount,\n       ROUND(AVG(salary), 2) AS avg_salary\nFROM employees\nGROUP BY dept_id\nHAVING COUNT(*) >= 3\nORDER BY headcount DESC;"
            },
            {
                "title": "Big-spending customers (WHERE + HAVING)",
                "description": "Filter completed orders first, then keep customers spending over 40,000.",
                "sql": "SELECT customer_id,\n       COUNT(*) AS order_count,\n       SUM(amount) AS total_spent\nFROM orders\nWHERE status = 'Completed'\nGROUP BY customer_id\nHAVING SUM(amount) > 40000\nORDER BY total_spent DESC;"
            }
        ],
        "activity": {
            "title": "High-Revenue Products",
            "prompt": "Find every `product` with at least 3 orders AND total revenue greater than `50000`.",
            "hint": "Use `GROUP BY product HAVING COUNT(*) >= 3 AND SUM(amount) > 50000;`",
            "solution_sql": "SELECT product, COUNT(*) AS order_count, SUM(amount) AS revenue FROM orders GROUP BY product HAVING COUNT(*) >= 3 AND SUM(amount) > 50000;"
        },
        "quiz": [
            {
                "id": 1,
                "question": "What is the fundamental difference between `WHERE` and `HAVING`?",
                "options": ["HAVING is faster than WHERE", "WHERE filters rows before grouping; HAVING filters groups after aggregation", "They are identical", "HAVING works only on text"],
                "answer_index": 1,
                "explanation": "`WHERE` evaluates per row before `GROUP BY`, while `HAVING` evaluates per group after aggregates are computed."
            },
            {
                "id": 2,
                "question": "Which query correctly finds departments with average salary above 100,000?",
                "options": [
                    "SELECT dept_id FROM employees WHERE AVG(salary) > 100000 GROUP BY dept_id;",
                    "SELECT dept_id FROM employees GROUP BY dept_id HAVING AVG(salary) > 100000;",
                    "SELECT dept_id FROM employees HAVING salary > 100000;",
                    "SELECT dept_id FROM employees GROUP AVG(salary) > 100000;"
                ],
                "answer_index": 1,
                "explanation": "Aggregate conditions like `AVG(salary) > 100000` belong in `HAVING` after `GROUP BY`."
            },
            {
                "id": 3,
                "question": "Where does `HAVING` sit in SQL's logical execution order?",
                "options": ["Before FROM", "Between WHERE and GROUP BY", "After GROUP BY and before ORDER BY", "After LIMIT"],
                "answer_index": 2,
                "explanation": "The logical sequence is `FROM → WHERE → GROUP BY → HAVING → SELECT → ORDER BY → LIMIT`."
            },
            {
                "id": 4,
                "question": "Where should a simple filter like `status = 'Completed'` be placed for best performance?",
                "options": ["In HAVING", "In WHERE", "In ORDER BY", "Inside COUNT()"],
                "answer_index": 1,
                "explanation": "Filtering rows early in `WHERE` shrinks the dataset before grouping and aggregation."
            },
            {
                "id": 5,
                "question": "Can a single SQL query contain BOTH `WHERE` and `HAVING`?",
                "options": ["No", "Yes", "Only in PostgreSQL", "Only without aggregates"],
                "answer_index": 1,
                "explanation": "Using both lets you filter raw rows first with `WHERE` and then filter summary groups with `HAVING`."
            }
        ]
    }
]
