"""Course topics 11 to 20: intermediate to advanced SQL concepts, 3D steps, examples, activities, and 5-question quizzes."""
from __future__ import annotations

TOPICS_11_TO_20 = [
    {
        "id": 11,
        "slug": "sql-constraints",
        "title": "SQL Constraints",
        "level": "Intermediate",
        "duration_minutes": 18,
        "scene_type": "constraints",
        "tagline": "Watch glowing 3D security shields validate every incoming row before storage.",
        "summary": "Constraints are rules enforced by the database engine to protect data quality and integrity. Instead of trusting every app to remember validation logic, the table itself rejects invalid inserts or updates.",
        "steps": [
            {
                "title": "1. NOT NULL Shield",
                "description": "Blocks any row missing a required field like `full_name` or `email`."
            },
            {
                "title": "2. UNIQUE Shield",
                "description": "Rejects duplicate email addresses or usernames across the entire table."
            },
            {
                "title": "3. CHECK & DEFAULT Shields",
                "description": "`CHECK (salary > 0)` blocks negative pay; `DEFAULT` auto-fills omitted values."
            },
            {
                "title": "4. Valid Rows Enter Storage",
                "description": "Only records that clear every constraint shield lock cleanly into the table."
            }
        ],
        "key_concepts": [
            "`NOT NULL`: disallows empty/missing values.",
            "`UNIQUE`: guarantees all non-NULL values are distinct.",
            "`CHECK (expr)`: enforces custom business rules (supported in MySQL 8.0+).",
            "`DEFAULT value`: provides a fallback when a column isn't supplied on INSERT."
        ],
        "examples": [
            {
                "title": "Verify unique emails exist",
                "description": "Compare total employees to distinct email count—UNIQUE guarantees they match.",
                "sql": "SELECT COUNT(*) AS total_rows,\n       COUNT(DISTINCT email) AS unique_emails,\n       COUNT(email) AS non_null_emails\nFROM employees;"
            },
            {
                "title": "Audit salary & order rules",
                "description": "Simulate a CHECK constraint verifying no negative salaries or orders exist.",
                "sql": "SELECT COUNT(*) AS invalid_salaries\nFROM employees\nWHERE salary <= 0;"
            }
        ],
        "activity": {
            "title": "Audit Order Amounts",
            "prompt": "Write a query to check if any rows in `orders` violate a hypothetical `CHECK (amount > 0)` rule or have NULL `status`.",
            "hint": "Filter `WHERE amount <= 0 OR status IS NULL`.",
            "solution_sql": "SELECT * FROM orders WHERE amount <= 0 OR status IS NULL;"
        },
        "quiz": [
            {
                "id": 1,
                "question": "Which constraint prevents duplicate values in an `email` column?",
                "options": ["NOT NULL", "UNIQUE", "DEFAULT", "INDEX"],
                "answer_index": 1,
                "explanation": "`UNIQUE` ensures no two rows share the same non-NULL value in that column."
            },
            {
                "id": 2,
                "question": "What does `CHECK (salary >= 0)` guarantee?",
                "options": ["Salary increases every year", "No row can store a negative salary", "Salary cannot be updated", "Salary is formatted as dollars"],
                "answer_index": 1,
                "explanation": "A `CHECK` constraint rejects inserts/updates where the boolean expression evaluates to FALSE."
            },
            {
                "id": 3,
                "question": "Which constraint automatically assigns `'Pending'` when no status is given during INSERT?",
                "options": ["AUTO_INCREMENT", "DEFAULT 'Pending'", "UNIQUE 'Pending'", "CHECK 'Pending'"],
                "answer_index": 1,
                "explanation": "`DEFAULT` supplies a fallback value when a column is omitted in an INSERT statement."
            },
            {
                "id": 4,
                "question": "Can a single table have multiple `UNIQUE` constraints?",
                "options": ["No, only one", "Yes, on as many columns as needed", "Only if there is no Primary Key", "Only on INT columns"],
                "answer_index": 1,
                "explanation": "A table has at most one Primary Key, but can have multiple `UNIQUE` constraints."
            },
            {
                "id": 5,
                "question": "Which two constraints combine to form the definition of a `PRIMARY KEY`?",
                "options": ["CHECK and DEFAULT", "NOT NULL and UNIQUE", "FOREIGN KEY and INDEX", "AUTO and NULL"],
                "answer_index": 1,
                "explanation": "Every primary key column must be both `NOT NULL` and `UNIQUE`."
            }
        ]
    },
    {
        "id": 12,
        "slug": "primary-key-foreign-key",
        "title": "Primary Key and Foreign Key",
        "level": "Intermediate",
        "duration_minutes": 22,
        "scene_type": "keys_fk",
        "tagline": "Follow glowing 3D laser bridges linking child foreign keys to parent primary keys.",
        "summary": "Keys turn isolated tables into a connected relational database. A **Primary Key (PK)** uniquely identifies every row inside its own table; a **Foreign Key (FK)** stores a reference to a parent table's PK to enforce referential integrity.",
        "steps": [
            {
                "title": "1. Parent Table Primary Key",
                "description": "`departments.dept_id` (gold spheres) uniquely identifies every department (1 to 6)."
            },
            {
                "title": "2. Child Table Foreign Key",
                "description": "`employees.dept_id` holds matching IDs pointing back to the parent department."
            },
            {
                "title": "3. Referential Bridge",
                "description": "Glowing arcs connect each employee to their real parent department—preventing orphan IDs like `dept_id = 99`."
            },
            {
                "title": "4. Composite & Self Keys",
                "description": "`employee_projects` uses a composite PK `(emp_id, project_id)` while `employees.manager_id` references `employees.emp_id`!"
            }
        ],
        "key_concepts": [
            "Every table should have one `PRIMARY KEY` (single or composite).",
            "A `FOREIGN KEY` prevents inserting a child row whose parent doesn't exist.",
            "`ON DELETE CASCADE` deletes child rows when the parent is deleted; `RESTRICT` blocks it.",
            "Self-referencing FKs model hierarchies like Employee → Manager."
        ],
        "examples": [
            {
                "title": "Trace FK relationships",
                "description": "See employees linked to their department ID and manager ID.",
                "sql": "SELECT emp_id, full_name, dept_id, manager_id\nFROM employees\nORDER BY dept_id, emp_id;"
            },
            {
                "title": "Inspect composite key table",
                "description": "View how `employee_projects` links `emp_id` and `project_id` in a many-to-many relation.",
                "sql": "SELECT * FROM employee_projects\nORDER BY project_id, emp_id;"
            }
        ],
        "activity": {
            "title": "Find Top-Level Managers",
            "prompt": "Find all employees whose self-referencing foreign key `manager_id` is NULL (they are department heads).",
            "hint": "Use `WHERE manager_id IS NULL`.",
            "solution_sql": "SELECT emp_id, full_name, job_title, dept_id FROM employees WHERE manager_id IS NULL;"
        },
        "quiz": [
            {
                "id": 1,
                "question": "How many Primary Keys can a single relational table have?",
                "options": ["Unlimited", "Exactly one (though it may span multiple columns as a composite key)", "Two", "Zero only"],
                "answer_index": 1,
                "explanation": "A table can have only one PRIMARY KEY definition, which may consist of one or multiple columns."
            },
            {
                "id": 2,
                "question": "What happens if you try to insert an employee with `dept_id = 999` when no such department exists and a FK is enforced?",
                "options": ["It silently sets dept_id to 1", "The database rejects the INSERT with a foreign key error", "It creates department 999 automatically", "It deletes the table"],
                "answer_index": 1,
                "explanation": "Referential integrity blocks orphan child rows pointing to nonexistent parent keys."
            },
            {
                "id": 3,
                "question": "What is a junction (bridge) table like `employee_projects` used for?",
                "options": ["Storing passwords", "Modeling a many-to-many relationship between two tables", "Replacing backups", "Sorting numbers"],
                "answer_index": 1,
                "explanation": "An employee can work on many projects and a project has many employees; a junction table resolves this with two FKs."
            },
            {
                "id": 4,
                "question": "What is `employees.manager_id` referencing `employees.emp_id` called?",
                "options": ["Cross key", "Self-referencing foreign key", "Duplicate key", "Natural lock"],
                "answer_index": 1,
                "explanation": "A self-referencing FK models hierarchical trees inside a single table."
            },
            {
                "id": 5,
                "question": "What does `ON DELETE CASCADE` do on a foreign key?",
                "options": ["Prevents deleting the parent", "Automatically deletes matching child rows when the parent row is deleted", "Copies rows to a backup", "Drops the column"],
                "answer_index": 1,
                "explanation": "`CASCADE` propagates parent deletions to referencing child rows automatically."
            }
        ]
    },
    {
        "id": 13,
        "slug": "sql-joins",
        "title": "SQL Joins",
        "level": "Intermediate",
        "duration_minutes": 25,
        "scene_type": "sql_joins",
        "tagline": "Interactive 3D Venn & table-bridge visualizer for INNER, LEFT, RIGHT, and CROSS JOINs.",
        "summary": "JOINs combine columns from two or more tables into one unified result using related key columns. Understanding **INNER JOIN**, **LEFT JOIN**, **RIGHT JOIN**, and **SELF JOIN** is one of the most valuable skills in SQL.",
        "steps": [
            {
                "title": "1. INNER JOIN (Overlap)",
                "description": "Returns only rows where matching keys exist in BOTH tables (glowing center intersection)."
            },
            {
                "title": "2. LEFT JOIN (All Left + Matches)",
                "description": "Keeps every row from the left table (`departments`), filling unmatched right fields with `NULL`."
            },
            {
                "title": "3. Multi-Table & Junction JOINs",
                "description": "Chain JOINs across `employees → employee_projects → projects` to answer rich business questions."
            },
            {
                "title": "4. SELF JOIN (Hierarchies)",
                "description": "Join `employees e` to `employees m` on `e.manager_id = m.emp_id` to show each employee's manager name."
            }
        ],
        "key_concepts": [
            "Always specify explicit `ON a.key = b.key` conditions to avoid accidental Cartesian products.",
            "Use short table aliases (`e`, `d`, `o`, `c`) for readability.",
            "`LEFT JOIN` + `WHERE right.id IS NULL` finds unmatched records (anti-join).",
            "In MySQL, emulate `FULL OUTER JOIN` with `LEFT JOIN ... UNION RIGHT JOIN ...`."
        ],
        "examples": [
            {
                "title": "INNER JOIN employees & departments",
                "description": "Replace cryptic `dept_id` numbers with real department names and cities.",
                "sql": "SELECT e.full_name, e.job_title, d.dept_name, d.location, e.salary\nFROM employees e\nINNER JOIN departments d ON e.dept_id = d.dept_id\nORDER BY d.dept_name, e.salary DESC;"
            },
            {
                "title": "SELF JOIN: Employee & Manager",
                "description": "Use `LEFT JOIN` to keep top-level leaders who have no manager.",
                "sql": "SELECT e.full_name AS employee,\n       e.job_title,\n       COALESCE(m.full_name, '— Top Lead —') AS manager\nFROM employees e\nLEFT JOIN employees m ON e.manager_id = m.emp_id;"
            }
        ],
        "activity": {
            "title": "Customer Order Report",
            "prompt": "Join `customers` and `orders` to display `company_name`, `city`, `order_id`, `product`, and `amount` for all completed orders.",
            "hint": "Join `customers c INNER JOIN orders o ON c.customer_id = o.customer_id` and filter `WHERE o.status = 'Completed'`.",
            "solution_sql": "SELECT c.company_name, c.city, o.order_id, o.product, o.amount FROM customers c INNER JOIN orders o ON c.customer_id = o.customer_id WHERE o.status = 'Completed' ORDER BY o.amount DESC;"
        },
        "quiz": [
            {
                "id": 1,
                "question": "Which JOIN returns ALL rows from the left table and NULLs when no right-table match exists?",
                "options": ["INNER JOIN", "LEFT JOIN", "CROSS JOIN", "NATURAL DROP"],
                "answer_index": 1,
                "explanation": "`LEFT JOIN` preserves every left row and fills unmatched right columns with `NULL`."
            },
            {
                "id": 2,
                "question": "What happens if you join two tables without an `ON` condition (`CROSS JOIN`) of 6 rows and 15 rows?",
                "options": ["Returns 15 rows", "Returns 6 rows", "Returns 6 × 15 = 90 rows (Cartesian product)", "Returns 0 rows"],
                "answer_index": 2,
                "explanation": "Without a matching predicate, every row in table A pairs with every row in table B."
            },
            {
                "id": 3,
                "question": "Which JOIN type is used to pair each employee with their manager inside the SAME `employees` table?",
                "options": ["CROSS JOIN", "SELF JOIN", "UNION", "INDEX JOIN"],
                "answer_index": 1,
                "explanation": "A self join aliases the same table twice (e.g., `employees e` and `employees m`) to connect related rows."
            },
            {
                "id": 4,
                "question": "Which pattern finds customers who have placed ZERO orders?",
                "options": [
                    "INNER JOIN ... WHERE o.order_id = 0",
                    "LEFT JOIN orders o ON c.customer_id = o.customer_id WHERE o.order_id IS NULL",
                    "RIGHT JOIN ... WHERE c.customer_id > 0",
                    "GROUP BY c.customer_id"
                ],
                "answer_index": 1,
                "explanation": "A `LEFT JOIN` followed by `WHERE o.order_id IS NULL` isolates left rows with no matching right row."
            },
            {
                "id": 5,
                "question": "Which JOIN keeps only rows that have matching key values in BOTH tables?",
                "options": ["LEFT JOIN", "RIGHT JOIN", "INNER JOIN", "FULL OUTER JOIN"],
                "answer_index": 2,
                "explanation": "`INNER JOIN` returns strictly the intersection of matching rows."
            }
        ]
    },
    {
        "id": 14,
        "slug": "subqueries",
        "title": "Subqueries",
        "level": "Intermediate",
        "duration_minutes": 22,
        "scene_type": "subqueries",
        "tagline": "Step inside nested 3D query chambers feeding results upward to the outer query.",
        "summary": "A subquery is a `SELECT` query nested inside another SQL statement (`WHERE`, `FROM`, or `SELECT`). It lets you solve multi-step questions like 'Who earns more than the company average?' in one clean statement.",
        "steps": [
            {
                "title": "1. Inner Chamber Evaluates First",
                "description": "The nested cube computes `(SELECT AVG(salary) FROM employees)` -> e.g. `96,200`."
            },
            {
                "title": "2. Value Passes Upward",
                "description": "The computed scalar (or list/table) rises through a luminous conduit into the outer query."
            },
            {
                "title": "3. Outer Query Filters",
                "description": "Now the outer chamber runs `WHERE salary > 96200` against all employees."
            },
            {
                "title": "4. Correlated Subqueries",
                "description": "When the inner query references the outer row (`e.dept_id`), it compares each employee against *their own department* average!"
            }
        ],
        "key_concepts": [
            "**Scalar subquery**: returns 1 row, 1 column (used with `=`, `>`, `<`).",
            "**List subquery**: returns 1 column, many rows (used with `IN`, `ANY`, `ALL`).",
            "**Derived table**: a subquery in `FROM (...) AS t`.",
            "`EXISTS` returns true as soon as the inner query finds even one matching row."
        ],
        "examples": [
            {
                "title": "Employees above company average",
                "description": "Scalar subquery inside `WHERE`.",
                "sql": "SELECT full_name, job_title, salary\nFROM employees\nWHERE salary > (SELECT AVG(salary) FROM employees)\nORDER BY salary DESC;"
            },
            {
                "title": "Correlated subquery: above dept avg",
                "description": "Compare each employee to their *own* department's average salary.",
                "sql": "SELECT e.full_name, e.dept_id, e.salary\nFROM employees e\nWHERE e.salary > (\n  SELECT AVG(e2.salary)\n  FROM employees e2\n  WHERE e2.dept_id = e.dept_id\n)\nORDER BY e.dept_id, e.salary DESC;"
            }
        ],
        "activity": {
            "title": "Find Customers with Enterprise Orders",
            "prompt": "Use a subquery with `IN` to find all customers who have placed an order with `amount > 30000`.",
            "hint": "Use `WHERE customer_id IN (SELECT customer_id FROM orders WHERE amount > 30000)`.",
            "solution_sql": "SELECT company_name, city, segment FROM customers WHERE customer_id IN (SELECT customer_id FROM orders WHERE amount > 30000);"
        },
        "quiz": [
            {
                "id": 1,
                "question": "In a non-correlated scalar subquery inside `WHERE`, which query runs first?",
                "options": ["The outer query", "The inner subquery", "Both run randomly", "Neither"],
                "answer_index": 1,
                "explanation": "An independent inner subquery evaluates first and hands its result to the outer query."
            },
            {
                "id": 2,
                "question": "Which operator should replace `=` when a subquery returns multiple rows?",
                "options": ["EQUALS", "IN", "LIKE", "BETWEEN"],
                "answer_index": 1,
                "explanation": "Comparing with `=` fails on multi-row subqueries; use `IN`, `ANY`, or `ALL`."
            },
            {
                "id": 3,
                "question": "What defines a *correlated* subquery?",
                "options": ["It returns 10 rows", "It references a column from the outer query", "It uses ORDER BY", "It has no FROM clause"],
                "answer_index": 1,
                "explanation": "A correlated subquery depends on the outer query's current row."
            },
            {
                "id": 4,
                "question": "What is a subquery placed inside the `FROM` clause called?",
                "options": ["Derived table (inline view)", "Foreign key", "Primary index", "Trigger"],
                "answer_index": 0,
                "explanation": "A `FROM (SELECT ...) AS sub` acts as a temporary virtual table (derived table)."
            },
            {
                "id": 5,
                "question": "What does `EXISTS (SELECT ...)` evaluate to?",
                "options": ["The row count", "TRUE if at least one row matches, otherwise FALSE", "The average value", "The first column"],
                "answer_index": 1,
                "explanation": "`EXISTS` short-circuits and returns TRUE the moment any matching row is found."
            }
        ]
    },
    {
        "id": 15,
        "slug": "sql-views",
        "title": "SQL Views",
        "level": "Advanced",
        "duration_minutes": 18,
        "scene_type": "sql_views",
        "tagline": "Project a floating 3D holographic lens that presents a clean, reusable virtual table.",
        "summary": "A **View** is a saved SQL query that behaves like a virtual table. It stores no duplicated data of its own—every time you query the view, the database dynamically projects the live rows through the view's lens, simplifying complex joins and hiding sensitive columns.",
        "steps": [
            {
                "title": "1. Underlying Base Table",
                "description": "`employees` holds all rows including lower salaries, emails, and internal IDs."
            },
            {
                "title": "2. Holographic View Lens",
                "description": "Our pre-built `high_earners` view defines `SELECT emp_id, full_name, dept_id, job_title, salary FROM employees WHERE salary >= 100000`."
            },
            {
                "title": "3. Virtual Projection",
                "description": "Only rows matching the view definition shine through the floating glass plane."
            },
            {
                "title": "4. Live & Secure Reuse",
                "description": "If base data changes, querying the view immediately reflects fresh data—while hiding restricted columns like `email`."
            }
        ],
        "key_concepts": [
            "`CREATE VIEW v AS SELECT ...;` defines a reusable virtual table.",
            "Views improve security by exposing only safe columns/rows to analysts.",
            "Views simplify reporting by packaging multi-table JOINs once.",
            "Standard views do not duplicate disk storage; materialized views do (not native in vanilla MySQL)."
        ],
        "examples": [
            {
                "title": "Query the pre-built high_earners view",
                "description": "Treat `high_earners` just like a normal table!",
                "sql": "SELECT * FROM high_earners\nORDER BY salary DESC;"
            },
            {
                "title": "Join a view with departments",
                "description": "Views compose seamlessly with real tables.",
                "sql": "SELECT h.full_name, d.dept_name, h.salary\nFROM high_earners h\nINNER JOIN departments d ON h.dept_id = d.dept_id;"
            }
        ],
        "activity": {
            "title": "Aggregate Over a View",
            "prompt": "Query the `high_earners` view grouped by `dept_id` to show how many high earners are in each department and their average salary.",
            "hint": "Use `SELECT dept_id, COUNT(*), ROUND(AVG(salary), 2) FROM high_earners GROUP BY dept_id;`",
            "solution_sql": "SELECT dept_id, COUNT(*) AS high_earner_count, ROUND(AVG(salary), 2) AS avg_salary FROM high_earners GROUP BY dept_id;"
        },
        "quiz": [
            {
                "id": 1,
                "question": "Does a standard SQL VIEW store a separate physical copy of the table's rows?",
                "options": ["Yes, always", "No, it stores only the SELECT query definition", "Only for numeric columns", "Only when using ORDER BY"],
                "answer_index": 1,
                "explanation": "A standard view is virtual: it saves the query logic and executes it against live base tables."
            },
            {
                "id": 2,
                "question": "Which is a major security benefit of SQL views?",
                "options": ["They compress passwords", "They expose only selected columns/rows without granting access to the full base table", "They disable logins", "They automatically encrypt backups"],
                "answer_index": 1,
                "explanation": "Views let you grant read access to safe projections (e.g., hiding emails or SSNs)."
            },
            {
                "id": 3,
                "question": "Which SQL command removes an existing view safely if it exists?",
                "options": ["DELETE VIEW my_view;", "DROP VIEW IF EXISTS my_view;", "CLEAR VIEW my_view;", "REMOVE TABLE my_view;"],
                "answer_index": 1,
                "explanation": "`DROP VIEW IF EXISTS view_name;` removes the view definition without deleting base table rows."
            },
            {
                "id": 4,
                "question": "If a new employee with salary 150,000 is inserted into `employees`, what appears when querying `high_earners`?",
                "options": ["The old cached data only", "The new employee immediately appears in the view", "An error occurs", "Nothing until DROP VIEW"],
                "answer_index": 1,
                "explanation": "Because standard views query the live base tables dynamically, updates appear right away."
            },
            {
                "id": 5,
                "question": "Can you JOIN a view with a regular table?",
                "options": ["No", "Yes, views behave like tables in SELECT queries", "Only with CROSS JOIN", "Only if both have the same name"],
                "answer_index": 1,
                "explanation": "Views can be queried, filtered, aggregated, and joined just like ordinary tables."
            }
        ]
    },
    {
        "id": 16,
        "slug": "sql-indexes",
        "title": "SQL Indexes",
        "level": "Advanced",
        "duration_minutes": 22,
        "scene_type": "sql_indexes",
        "tagline": "Climb a glowing 3D B-Tree index to see why indexed lookups beat full table scans.",
        "summary": "Without an index, finding a row forces a **Full Table Scan**—checking every row one by one (`O(n)`). An **Index** (typically a **B-Tree**) creates a sorted lookup tree that jumps straight to matching rows in logarithmic steps (`O(log n)`).",
        "steps": [
            {
                "title": "1. Root Node Split",
                "description": "Search begins at the top B-Tree root node, cutting the remaining search space dramatically."
            },
            {
                "title": "2. Branch Traversal",
                "description": "Comparing the target key guides the glowing pulse down one narrow branch—ignoring the other branches."
            },
            {
                "title": "3. Leaf Node Hit",
                "description": "The leaf node holds the exact row pointer, jumping directly to the record without scanning the table."
            },
            {
                "title": "4. Read vs Write Trade-Off",
                "description": "Indexes make `SELECT/WHERE/JOIN` blazing fast, at the cost of extra disk space and slightly slower `INSERT/UPDATE/DELETE`."
            }
        ],
        "key_concepts": [
            "Primary keys automatically create clustered/unique indexes.",
            "Index columns used frequently in `WHERE`, `JOIN ON`, and `ORDER BY`.",
            "Composite index `(a, b)` helps queries filtering on `a` or `(a, b)` (leftmost prefix rule).",
            "Use `EXPLAIN SELECT ...` to verify whether a query uses an index!"
        ],
        "examples": [
            {
                "title": "Inspect query plan with EXPLAIN",
                "description": "See how the engine locates employees in department 1 using `idx_employees_dept`.",
                "sql": "EXPLAIN SELECT full_name, salary\nFROM employees\nWHERE dept_id = 1;"
            },
            {
                "title": "Compare indexed customer lookup",
                "description": "Check the execution plan when joining orders by indexed `customer_id`.",
                "sql": "EXPLAIN SELECT o.order_id, o.amount\nFROM orders o\nWHERE o.customer_id = 1;"
            }
        ],
        "activity": {
            "title": "Analyze a Join Execution Plan",
            "prompt": "Run `EXPLAIN` on a query joining `employees` and `departments` on `dept_id` to inspect the query plan.",
            "hint": "Prefix your SELECT statement with `EXPLAIN`.",
            "solution_sql": "EXPLAIN SELECT e.full_name, d.dept_name FROM employees e INNER JOIN departments d ON e.dept_id = d.dept_id;"
        },
        "quiz": [
            {
                "id": 1,
                "question": "Which data structure do most relational databases use by default for standard indexes?",
                "options": ["Unsorted array", "B-Tree (or B+Tree)", "Stack", "Circular queue"],
                "answer_index": 1,
                "explanation": "Balanced B-Trees keep keys sorted and support fast `O(log n)` equality and range lookups."
            },
            {
                "id": 2,
                "question": "What is the main downside of putting indexes on EVERY column of a table?",
                "options": ["SELECT stops working", "Extra storage and slower INSERT/UPDATE/DELETE writes", "Foreign keys are deleted", "Rows lose precision"],
                "answer_index": 1,
                "explanation": "Every write must update all relevant indexes, increasing maintenance overhead and disk usage."
            },
            {
                "id": 3,
                "question": "What does `EXPLAIN` before a SELECT query show you?",
                "options": ["The formatted HTML", "The query execution plan (scans vs index lookups)", "A tutorial video", "Database passwords"],
                "answer_index": 1,
                "explanation": "`EXPLAIN` reveals how the optimizer plans to execute the query, including whether indexes are used."
            },
            {
                "id": 4,
                "question": "For a composite index on `(dept_id, salary)`, which WHERE clause benefits MOST directly (leftmost prefix rule)?",
                "options": ["WHERE salary > 100000", "WHERE dept_id = 1 AND salary > 100000", "WHERE full_name LIKE 'A%'", "WHERE hire_date = '2024-01-01'"],
                "answer_index": 1,
                "explanation": "B-Tree composite indexes are sorted by the leading column first (`dept_id`), then `salary`."
            },
            {
                "id": 5,
                "question": "What is a lookup without any usable index called?",
                "options": ["Fast seek", "Full table scan", "Hash jump", "Cache hit"],
                "answer_index": 1,
                "explanation": "A full table scan reads every row sequentially to test the `WHERE` condition."
            }
        ]
    },
    {
        "id": 17,
        "slug": "sql-functions",
        "title": "SQL Functions",
        "level": "Advanced",
        "duration_minutes": 20,
        "scene_type": "sql_functions",
        "tagline": "Feed raw values into glowing 3D transformer pods for string, math, date, and conditional logic.",
        "summary": "Scalar SQL functions transform values row-by-row inside queries. Clean messy text (`UPPER`, `LOWER`, `TRIM`, `LENGTH`), compute math (`ROUND`, `ABS`), handle missing values (`COALESCE`), and build conditional buckets (`CASE WHEN`).",
        "steps": [
            {
                "title": "1. String Transformer Pod",
                "description": "`UPPER()`, `LOWER()`, `SUBSTR()`, and `LENGTH()` reshape text columns instantly."
            },
            {
                "title": "2. Numeric & Null Pod",
                "description": "`ROUND()` formats decimals; `COALESCE(val, fallback)` safely replaces `NULL`."
            },
            {
                "title": "3. Conditional CASE Pod",
                "description": "`CASE WHEN salary >= 120000 THEN 'Senior Band' ... END` labels rows right inside SQL."
            },
            {
                "title": "4. Transformed Output Stream",
                "description": "Every input cube exits as a polished, report-ready output cube."
            }
        ],
        "key_concepts": [
            "`COALESCE(a, b, c)` returns the first non-NULL expression in the list.",
            "`CASE WHEN ... THEN ... ELSE ... END` implements if/else logic inside SQL.",
            "`ROUND(num, decimals)` keeps reports clean.",
            "String/date helper names vary slightly between MySQL and SQLite (standard ANSI functions like `UPPER`, `LENGTH`, `COALESCE`, `CASE` work in both!)."
        ],
        "examples": [
            {
                "title": "Classify salaries with CASE WHEN",
                "description": "Segment employees into compensation bands using conditional logic.",
                "sql": "SELECT UPPER(full_name) AS employee,\n       salary,\n       CASE\n         WHEN salary >= 120000 THEN 'Executive / Lead'\n         WHEN salary >= 85000 THEN 'Mid-Senior'\n         ELSE 'Core / Junior'\n       END AS salary_band\nFROM employees\nORDER BY salary DESC;"
            },
            {
                "title": "COALESCE & string functions",
                "description": "Clean NULL manager IDs and inspect email length.",
                "sql": "SELECT full_name,\n       LENGTH(email) AS email_chars,\n       COALESCE(CAST(manager_id AS CHAR), 'TOP LEVEL') AS manager_ref\nFROM employees;"
            }
        ],
        "activity": {
            "title": "Tier Orders by Size",
            "prompt": "Select `order_id`, `product`, `amount`, and a `CASE` column called `order_tier`: `'Large'` (>= 25000), `'Medium'` (>= 10000), else `'Small'`.",
            "hint": "Use `CASE WHEN amount >= 25000 THEN 'Large' WHEN amount >= 10000 THEN 'Medium' ELSE 'Small' END AS order_tier`.",
            "solution_sql": "SELECT order_id, product, amount, CASE WHEN amount >= 25000 THEN 'Large' WHEN amount >= 10000 THEN 'Medium' ELSE 'Small' END AS order_tier FROM orders ORDER BY amount DESC;"
        },
        "quiz": [
            {
                "id": 1,
                "question": "What does `COALESCE(NULL, NULL, 'Default', 'Backup')` return?",
                "options": ["NULL", "'Default'", "'Backup'", "An error"],
                "answer_index": 1,
                "explanation": "`COALESCE` returns the first non-NULL argument from left to right."
            },
            {
                "id": 2,
                "question": "Which SQL expression implements if-then-else branching inside a SELECT query?",
                "options": ["SWITCH ... BREAK", "CASE WHEN ... THEN ... ELSE ... END", "IFELSE ... DONE", "TRY ... CATCH"],
                "answer_index": 1,
                "explanation": "Standard SQL uses `CASE WHEN condition THEN result ELSE fallback END`."
            },
            {
                "id": 3,
                "question": "Which function converts `'aarav sharma'` to `'AARAV SHARMA'`?",
                "options": ["CAPS()", "UPPER()", "BIG()", "TITLE()"],
                "answer_index": 1,
                "explanation": "`UPPER()` transforms all alphabetic characters to uppercase."
            },
            {
                "id": 4,
                "question": "What does `ROUND(123.456, 2)` return?",
                "options": ["123", "123.45", "123.46", "123.5"],
                "answer_index": 2,
                "explanation": "`ROUND(123.456, 2)` rounds to two decimal places: `123.46`."
            },
            {
                "id": 5,
                "question": "In a `CASE WHEN` expression, what is returned if NO condition matches and there is no `ELSE` clause?",
                "options": ["0", "Empty string", "NULL", "The first row value"],
                "answer_index": 2,
                "explanation": "Without an `ELSE` branch, unmatched rows evaluate to `NULL`."
            }
        ]
    },
    {
        "id": 18,
        "slug": "advanced-sql-queries",
        "title": "Advanced SQL Queries",
        "level": "Advanced",
        "duration_minutes": 25,
        "scene_type": "advanced_queries",
        "tagline": "Orchestrate multi-stage 3D pipelines using CTEs (`WITH`) and Set Operations (`UNION`).",
        "summary": "Real analytics queries rarely fit into a single step. **Common Table Expressions (CTEs)** let you write modular, readable stages using `WITH`. **Set Operations** (`UNION`, `UNION ALL`, `INTERSECT`, `EXCEPT`) stack or compare result sets cleanly.",
        "steps": [
            {
                "title": "1. Stage 1 CTE (`dept_stats`)",
                "description": "Compute department totals and averages inside a named temporary block."
            },
            {
                "title": "2. Stage 2 CTE (`high_budget`)",
                "description": "Chain a second CTE referencing the first—replacing messy nested subqueries."
            },
            {
                "title": "3. Set Pipeline (`UNION`)",
                "description": "Stack rows vertically from two SELECTs with matching column counts and types."
            },
            {
                "title": "4. Clean Final Output",
                "description": "The final `SELECT` reads like crisp, self-documenting English prose."
            }
        ],
        "key_concepts": [
            "`WITH cte AS (...) SELECT ...` improves readability over deeply nested subqueries.",
            "`UNION` removes duplicates; `UNION ALL` keeps all rows and is faster.",
            "Recursive CTEs (`WITH RECURSIVE`) traverse org charts and trees.",
            "Conditional aggregation (`SUM(CASE WHEN ... THEN 1 ELSE 0 END)`) pivots rows into columns!"
        ],
        "examples": [
            {
                "title": "Multi-stage CTE pipeline",
                "description": "Calculate department averages first, then find employees beating their team average.",
                "sql": "WITH dept_avg AS (\n  SELECT dept_id, ROUND(AVG(salary), 2) AS avg_sal\n  FROM employees\n  GROUP BY dept_id\n)\nSELECT e.full_name, d.dept_name, e.salary, da.avg_sal,\n       ROUND(e.salary - da.avg_sal, 2) AS above_avg_by\nFROM employees e\nJOIN dept_avg da ON e.dept_id = da.dept_id\nJOIN departments d ON e.dept_id = d.dept_id\nWHERE e.salary > da.avg_sal\nORDER BY above_avg_by DESC;"
            },
            {
                "title": "Conditional aggregation pivot",
                "description": "Count Completed, Pending, and Cancelled orders per customer segment.",
                "sql": "SELECT c.segment,\n       SUM(CASE WHEN o.status = 'Completed' THEN 1 ELSE 0 END) AS completed,\n       SUM(CASE WHEN o.status = 'Pending' THEN 1 ELSE 0 END) AS pending,\n       SUM(CASE WHEN o.status = 'Cancelled' THEN 1 ELSE 0 END) AS cancelled\nFROM customers c\nJOIN orders o ON c.customer_id = o.customer_id\nGROUP BY c.segment;"
            }
        ],
        "activity": {
            "title": "CTE for Customer Spending",
            "prompt": "Write a CTE `customer_totals` summing completed order `amount` per `customer_id`, then join it to `customers` to show company name, city, and total spent descending.",
            "hint": "Start with `WITH customer_totals AS (SELECT customer_id, SUM(amount) AS total_spent FROM orders WHERE status = 'Completed' GROUP BY customer_id)`.",
            "solution_sql": "WITH customer_totals AS (SELECT customer_id, SUM(amount) AS total_spent FROM orders WHERE status = 'Completed' GROUP BY customer_id) SELECT c.company_name, c.city, ct.total_spent FROM customers c JOIN customer_totals ct ON c.customer_id = ct.customer_id ORDER BY ct.total_spent DESC;"
        },
        "quiz": [
            {
                "id": 1,
                "question": "Which keyword begins a Common Table Expression (CTE)?",
                "options": ["LET", "WITH", "TEMP", "CTE"],
                "answer_index": 1,
                "explanation": "CTEs begin with `WITH cte_name AS (SELECT ...)` before the main query."
            },
            {
                "id": 2,
                "question": "What is the key difference between `UNION` and `UNION ALL`?",
                "options": ["UNION sorts randomly", "UNION removes duplicate rows; UNION ALL keeps all rows and is faster", "UNION ALL drops NULLs", "No difference"],
                "answer_index": 1,
                "explanation": "`UNION` deduplicates combined results; `UNION ALL` skips deduplication for better performance."
            },
            {
                "id": 3,
                "question": "For `UNION` to succeed between two SELECT queries, what must match?",
                "options": ["Table names", "Number of columns and compatible data types", "Number of rows", "Primary keys"],
                "answer_index": 1,
                "explanation": "Both queries in a set operation must output the same column count with compatible types."
            },
            {
                "id": 4,
                "question": "What technique turns status rows into separate count columns (`Completed`, `Pending`, `Cancelled`)?",
                "options": ["Conditional aggregation with SUM(CASE WHEN ... THEN 1 ELSE 0 END)", "ORDER BY status", "DROP COLUMN", "DISTINCT"],
                "answer_index": 0,
                "explanation": "Combining `SUM()` or `COUNT()` with `CASE WHEN` cleanly pivots categories into columns."
            },
            {
                "id": 5,
                "question": "When is `WITH RECURSIVE` especially useful?",
                "options": ["Simple SELECT * queries", "Traversing hierarchical trees like org charts or category paths", "Formatting dates", "Creating indexes"],
                "answer_index": 1,
                "explanation": "Recursive CTEs repeatedly reference themselves to walk parent-child graphs."
            }
        ]
    },
    {
        "id": 19,
        "slug": "window-functions",
        "title": "Window Functions",
        "level": "Advanced",
        "duration_minutes": 26,
        "scene_type": "window_functions",
        "tagline": "Slide a glowing 3D glass window over partitioned rows without collapsing a single row.",
        "summary": "Unlike `GROUP BY`, which collapses rows into one summary row per group, **Window Functions** compute rankings, running totals, and neighbor comparisons (`LAG`/`LEAD`) **while preserving every individual row**.",
        "steps": [
            {
                "title": "1. PARTITION BY Planes",
                "description": "Rows organize into vertical glass lanes—one lane per `dept_id`—without collapsing."
            },
            {
                "title": "2. ORDER BY Inside Lane",
                "description": "Inside each department plane, rows sort from highest salary to lowest."
            },
            {
                "title": "3. Slide the Window Frame",
                "description": "A luminous frame glides down each lane calculating `RANK()`, `ROW_NUMBER()`, and running `SUM()`."
            },
            {
                "title": "4. Enriched Original Rows",
                "description": "Every single employee returns with their rank, team average, and salary gap side by side!"
            }
        ],
        "key_concepts": [
            "`ROW_NUMBER()`: unique 1, 2, 3 sequence per partition.",
            "`RANK()` vs `DENSE_RANK()`: ties get the same rank; `RANK()` leaves gaps, `DENSE_RANK()` does not.",
            "`LAG(col)` / `LEAD(col)` peek at the previous or next row in the partition.",
            "`SUM(amount) OVER (ORDER BY order_date)` computes a cumulative running total."
        ],
        "examples": [
            {
                "title": "Rank salaries within each department",
                "description": "Compare `ROW_NUMBER`, `RANK`, and department average alongside each employee.",
                "sql": "SELECT d.dept_name,\n       e.full_name,\n       e.salary,\n       RANK() OVER (PARTITION BY e.dept_id ORDER BY e.salary DESC) AS dept_rank,\n       ROUND(AVG(e.salary) OVER (PARTITION BY e.dept_id), 2) AS dept_avg\nFROM employees e\nJOIN departments d ON e.dept_id = d.dept_id\nORDER BY d.dept_name, dept_rank;"
            },
            {
                "title": "Running revenue total over time",
                "description": "Cumulative sum across completed orders using `OVER (ORDER BY ...)`.",
                "sql": "SELECT order_id, order_date, amount,\n       SUM(amount) OVER (ORDER BY order_date, order_id) AS running_total\nFROM orders\nWHERE status = 'Completed'\nORDER BY order_date, order_id;"
            }
        ],
        "activity": {
            "title": "Find #1 Highest Paid per Department",
            "prompt": "Wrap `ROW_NUMBER() OVER (PARTITION BY dept_id ORDER BY salary DESC) AS rn` inside a CTE, then select only rows where `rn = 1`.",
            "hint": "Use `WITH ranked AS (...) SELECT * FROM ranked WHERE rn = 1;`",
            "solution_sql": "WITH ranked AS (SELECT dept_id, full_name, job_title, salary, ROW_NUMBER() OVER (PARTITION BY dept_id ORDER BY salary DESC) AS rn FROM employees) SELECT dept_id, full_name, job_title, salary FROM ranked WHERE rn = 1;"
        },
        "quiz": [
            {
                "id": 1,
                "question": "How do Window Functions differ from `GROUP BY`?",
                "options": ["Window functions delete rows", "Window functions compute aggregates/ranks WITHOUT collapsing rows into fewer output rows", "GROUP BY uses OVER()", "They are identical"],
                "answer_index": 1,
                "explanation": "Window functions keep every original row while adding calculated values from a defined window."
            },
            {
                "id": 2,
                "question": "If two employees tie for 1st place salary, what ranks does `DENSE_RANK()` assign to the top 3 employees?",
                "options": ["1, 2, 3", "1, 1, 3", "1, 1, 2", "1, 2, 2"],
                "answer_index": 2,
                "explanation": "`DENSE_RANK()` assigns no gaps after ties (1, 1, 2), whereas `RANK()` skips to 3 (1, 1, 3)."
            },
            {
                "id": 3,
                "question": "Which window function accesses a value from the *previous* row in the ordered partition?",
                "options": ["PREV()", "LAG()", "BACK()", "BEFORE()"],
                "answer_index": 1,
                "explanation": "`LAG(col, 1)` reads the prior row; `LEAD(col, 1)` reads the next row."
            },
            {
                "id": 4,
                "question": "Which clause is mandatory for every SQL window function?",
                "options": ["GROUP BY", "OVER (...)", "HAVING", "DISTINCT"],
                "answer_index": 1,
                "explanation": "The `OVER (PARTITION BY ... ORDER BY ...)` clause defines the window frame for the function."
            },
            {
                "id": 5,
                "question": "How do you filter on a window function's result like `rn = 1`?",
                "options": ["Directly in WHERE rn = 1", "Wrap it in a CTE or subquery, then filter in the outer WHERE", "Inside ORDER BY", "Inside FROM"],
                "answer_index": 1,
                "explanation": "Window functions run after `WHERE`, so wrap the query in a CTE or subquery to filter on its output."
            }
        ]
    },
    {
        "id": 20,
        "slug": "real-world-sql-projects",
        "title": "Real-World SQL Projects",
        "level": "Advanced",
        "duration_minutes": 30,
        "scene_type": "real_world_projects",
        "tagline": "Bring every SQL skill together in a live 3D executive analytics city.",
        "summary": "Time to ship real analytics! In this capstone module you combine **JOINs, CTEs, CASE, Aggregates, and Window Functions** to build executive dashboards, workforce utilization reports, and customer lifetime value rankings.",
        "steps": [
            {
                "title": "1. Multi-Table Architecture",
                "description": "6 connected tables (`departments`, `employees`, `projects`, `employee_projects`, `customers`, `orders`) form a 3D data skyline."
            },
            {
                "title": "2. Customer Lifetime Value",
                "description": "Join customers to completed orders, rank by revenue share, and flag VIP accounts."
            },
            {
                "title": "3. Engineering Utilization",
                "description": "Combine `employees`, `employee_projects`, and `projects` to detect overloaded or underutilized team members."
            },
            {
                "title": "4. Executive KPI Summary",
                "description": "Synthesize department payroll vs. active project budgets in one clean boardroom query."
            }
        ],
        "key_concepts": [
            "Start complex queries by clearly stating the *grain* (what does 1 output row represent?).",
            "Build CTEs step-by-step and validate row counts after each JOIN.",
            "Always separate test/draft filters (like `'Completed'` vs `'Cancelled'`) explicitly.",
            "Add thoughtful aliases and ordering so non-technical stakeholders can read results instantly."
        ],
        "examples": [
            {
                "title": "Capstone 1: Customer Lifetime Value & Share",
                "description": "Rank customers by completed spend, share of total revenue, and VIP tier.",
                "sql": "WITH clv AS (\n  SELECT c.company_name, c.segment, c.city,\n         COUNT(o.order_id) AS completed_orders,\n         SUM(o.amount) AS lifetime_value\n  FROM customers c\n  JOIN orders o ON c.customer_id = o.customer_id\n  WHERE o.status = 'Completed'\n  GROUP BY c.customer_id, c.company_name, c.segment, c.city\n)\nSELECT company_name, segment, city, completed_orders, lifetime_value,\n       ROUND(100.0 * lifetime_value / SUM(lifetime_value) OVER (), 1) AS revenue_share_pct,\n       RANK() OVER (ORDER BY lifetime_value DESC) AS clv_rank\nFROM clv\nORDER BY clv_rank;"
            },
            {
                "title": "Capstone 2: Workforce Allocation Report",
                "description": "Find total weekly hours assigned per employee across all active projects.",
                "sql": "SELECT e.full_name, d.dept_name, e.job_title,\n       COUNT(ep.project_id) AS project_count,\n       COALESCE(SUM(ep.hours_per_week), 0) AS total_hours,\n       CASE\n         WHEN COALESCE(SUM(ep.hours_per_week), 0) >= 40 THEN 'High Load'\n         WHEN COALESCE(SUM(ep.hours_per_week), 0) >= 25 THEN 'Optimal'\n         ELSE 'Available'\n       END AS capacity_status\nFROM employees e\nJOIN departments d ON e.dept_id = d.dept_id\nLEFT JOIN employee_projects ep ON e.emp_id = ep.emp_id\nGROUP BY e.emp_id, e.full_name, d.dept_name, e.job_title\nORDER BY total_hours DESC;"
            }
        ],
        "activity": {
            "title": "Executive Department Dashboard",
            "prompt": "Build a query showing each `dept_name`, its `headcount`, `total_payroll`, department `budget`, and remaining budget (`budget - total_payroll`).",
            "hint": "Join `departments` and `employees`, group by department, and subtract `SUM(e.salary)` from `d.budget`.",
            "solution_sql": "SELECT d.dept_name, d.location, COUNT(e.emp_id) AS headcount, SUM(e.salary) AS total_payroll, d.budget, (d.budget - SUM(e.salary)) AS remaining_budget FROM departments d LEFT JOIN employees e ON d.dept_id = e.dept_id GROUP BY d.dept_id, d.dept_name, d.location, d.budget ORDER BY remaining_budget DESC;"
        },
        "quiz": [
            {
                "id": 1,
                "question": "Before writing a complex multi-table analytical query, what is the smartest FIRST question to answer?",
                "options": ["What font color to use", "What does one row in the final result represent (the grain)?", "How many comments to delete", "Whether to use DISTINCT everywhere"],
                "answer_index": 1,
                "explanation": "Defining the result grain prevents accidental fan-out joins and wrong totals."
            },
            {
                "id": 2,
                "question": "In the Customer Lifetime Value query, why is `WHERE o.status = 'Completed'` critical?",
                "options": ["To speed up sorting", "To exclude cancelled and unpaid pending orders from recognized revenue", "SQL requires a WHERE clause with CTEs", "To hide customer names"],
                "answer_index": 1,
                "explanation": "Counting cancelled orders would overstate actual business revenue."
            },
            {
                "id": 3,
                "question": "In the Workforce Allocation query, why was `LEFT JOIN employee_projects` used instead of `INNER JOIN`?",
                "options": ["To make results shorter", "To keep employees assigned to 0 projects so they show as 'Available'", "Because INNER JOIN does not allow SUM", "To duplicate rows"],
                "answer_index": 1,
                "explanation": "`LEFT JOIN` ensures unassigned employees aren't silently dropped from capacity planning."
            },
            {
                "id": 4,
                "question": "What does `100.0 * lifetime_value / SUM(lifetime_value) OVER ()` calculate?",
                "options": ["Tax amount", "Each customer's percentage share of total company revenue", "Employee bonuses", "Row number"],
                "answer_index": 1,
                "explanation": "An empty `OVER ()` sums across the entire result set so each row can divide by the grand total."
            },
            {
                "id": 5,
                "question": "Why are CTEs ideal for real-world reporting pipelines?",
                "options": ["They remove the need for tables", "They break complex logic into named, testable stages", "They prevent all syntax errors automatically", "They replace backups"],
                "answer_index": 1,
                "explanation": "Modular CTEs make collaborative SQL maintainable, auditable, and easy to debug."
            }
        ]
    }
]
