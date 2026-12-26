# Data Engineering

Daily Data Engineering lessons.  

## Day 1: SQL Deep Dive  

### Tasks  

1. Download [NYC TLC taxi zone lookup CSV](https://github.com/DataTalksClub/nyc-tlc-data/releases/download/misc/taxi_zone_lookup.csv) and [one month of green taxi trips](https://github.com/DataTalksClub/nyc-tlc-data/releases/download/green/green_tripdata_2019-01.csv.gz) or from their [official page](https://www.nyc.gov/site/tlc/about/tlc-trip-record-data.page). Create `zones` and `trips` tables.  
2. Write 4 queries in `week1.sql` with comment above each one  
    - trips with their pickup and dropoff zone names (join `zones` twice, using aliases)  
    - trip count per pickup borough  
    - zones that had zero pickups that month (LEFT JOIN ... WHERE trip is NULL)  
    - any trips whose Location ID has no matching zone  
    - Why does LEFT JOIN trips t ON … WHERE t.fare_amount > 10 drop the zero-pickup zones? Where would you move that condition to keep them?  

## Day2: SQL Deep Dive  

### Tasks
Queries:
1. Trips and average fare per passenger_count
2. Total revenue per day, sorted by date
3. Pickup zones with more than 1,000 trips (HAVING)
4. Average tip % per payment_type, counting only trips with fare > 0 (WHERE + GROUP BY)
5. COUNT(*) vs COUNT(tip_amount) side by side. Explain any difference.  

## Day 3: SQL Deep Dive  

### Tasks  
1. The 3 longest trips in each pickup zone (ROW_NUMBER)
2. Days ranked by total fare (RANK vs DENSE_RANK, with a comment on how they differ)
3. A running total of daily revenue (SUM() OVER (ORDER BY day))
4. The day-over-day change in trip count (LAG)
5. A 7-day moving average of trips (ROWS BETWEEN 6 PRECEDING AND CURRENT ROW)

## Day 4: SQL Deep Dive  

### Tasks  
1. Rank pickup zones by trip count within each borough (RANK + PARTITION BY).
2. Find the top 3 longest trips per day (ROW_NUMBER in a CTE, then filter rn <= 3).
3. Show daily revenue with a 7-day moving average.
4. Show each day’s trip count next to the previous day’s, plus the % change (LAG).

## Day 5: SQL Deep Dive

### Tasks  
1. Write a query joining trips to the zone lookup twice (pickup + dropoff) and summing fares by borough. Compare COUNT(*) before vs after the joins — prove there’s no fan-out.
2. Write one NOT IN query, add a NULL to the subquery, watch it break, then fix it with NOT EXISTS.
3. Pick your slowest query from this week, run EXPLAIN ANALYZE, add an index, rerun, and note the before/after time as a comment in your .sql file.

## Day 8: Python for data  

### Tasks  
1. Build dataframe of 100k rows (an int id, a float, a date, a text category), save it as `.csv`, `.json`, `.parquet`  
2. Print each file's size and the `dtypes`  

## Day 9: Python for data  

### Tasks  
1. Load one month of NYC TLC taxi trips (or any data.gov.my CSV) into a DataFrame
2. Print df.info() and fix at least 2 wrong dtypes (for example, datetimes stored as strings)
3. Drop duplicates and any rows with a negative fare or distance, then print how many rows you removed
4. Run a groupby that matches one of your Week 1 SQL answers (for example, average fare by hour of day) and check that the numbers agree
5. Save the cleaned data with df.to_parquet("clean.parquet")  

## Day 10: Python for data  

### Tasks  
Write `fetch_weather.py` that calls the free Open-Meteo forecast API for Kuala Lumpur (lat 3.14, lon 101.69) and asks for `hourly=temperature_2m,precipitation`.  
1. Use requests.get(url, params=..., timeout=10) and raise_for_status().
2. Turn the hourly block into a DataFrame with columns time, temperature_2m, precipitation, and parse time as a datetime.
3. Print the row count, the date range and the hottest hour.
4. Save it to data/kl_weather.csv.  

## Day 11: Python for data  

### Tasks  
Write a `fetch_json(url, max_retries=3)` function that:  
1. sets a 10 s timeout and calls raise_for_status()  
2. retries on timeouts, 429 and 5xx with backoff (1 s, 2 s, 4 s), logging each attempt  
3. raises right away on other 4xx errors  
4. raises a clear custom IngestError once retries are used up  

Test against `https://httpbin.org/status/500`, `/status/404`, `/delay/15`  

## Day 12: Python for data  

### Tasks  
Pick a public JSON API (eg. `api.data.gov.my` or API you used this week)  
1. Use a bad URL or a 1-second timeout. The script should catch the error, log it, and exit with a non-zero code.
2. Check the response with resp.raise_for_status() and retry 3 times with backoff.
3. Put one string value into a numeric column. Find the problem with breakpoint() and fix it with an explicit astype or pd.to_numeric(errors="coerce").  

## Day 13: Python for data

### Tasks  
Write ingest.py against Open-Meteo (free, no key). Use hourly temperature and precipitation for Kuala Lumpur (lat 3.14, lon 101.69).

1. extract(): requests.get with timeout=10, plus 3 retries with backoff
2. transform(): build a DataFrame from hourly, parse time to datetime, and add an ingested_at column
3. load(): write to data/weather_YYYY-MM-DD.parquet with pyarrow
4. main() with argparse for --lat, --lon and --out, and a requirements.txt in a fresh venv  

## Day 14: Python for data  

### Tasks  
1. Swap the prints for logging, and wrap the main flow so any exception gets logged and ends with sys.exit(1).
2. Run pip freeze > requirements.txt. Then delete the venv, recreate it, reinstall, and run python ingest.py from a clean shell.
3. Add a README.md with these sections: What it does · How to run · What broke · What I learned.
4. Commit, push, and tick Week 2 in your plan’s progress checklist.  

## Day 15: Tooling + modeling  

### Tasks
Take CSV from Week 1 or 2 and write `inspect.sh` that prints:
1. Row count (minus header) and column count  
2. The header, one column name per line, numbered  
3. The top 5 most common values in a column you pass as a second argument  
4. How many rows have an empty value in that column  

Make it executable (`chmod +x`) add `set -euo pipefail`, and have it exist with clear message if file doesn't exists.  

## Day 16: Tooling + modeling  

### Tasks  
1. git switch -c feat/postgres-docker and add a placeholder docker-compose.yml plus a README line about it. Commit.  
2. Switch back to main, edit the same README line differently and commit, so the two branches now conflict.  
3. Merge the feature branch, resolve the conflict by hand and commit.  
4. Push both, open a pull request on GitHub (even into your own repo) and merge it.  

## Day 17: Tooling + modeling  

### Tasks  
1. Write a `docker-compose.yml` with a `postgres:16` service: user, password and DB set as env vars, port `5432:5432`, and a named volume mounted at `/var/lib/postgresql/data`.  
2. Add a second service, `pgadmin` (or just use `psql`), and connect to the DB.  
3. Create a table and insert 3 rows.
4. Run `docker compose down`, then `up -d` again.
✅ Done when your 3 rows are still there after the restart and the compose file is committed to your repo.  

## Day 18: Tooling + modeling  

### Tasks  
Using the data your `ingest.py` pulls:
1. Write down the grain in one sentence.  
2. Pick 1 fact table and at least 3 dimensions, including dim_date. List each table’s columns, with surrogate keys on the dimensions.  
3. Write the CREATE TABLE statements and run them in the Postgres you started in Docker this week.  
4. Insert 5 or more hand-made rows, then run one query that joins the fact table to two dimensions with a GROUP BY.  

## Day 19: Tooling + modeling  

### Tasks  
1. Write a docker-compose.yml with a postgres:16 service that has a named volume, a pg_isready healthcheck, and port 5432 mapped. Add a second service, pgadmin or adminer.
2. Write load.py to read your Parquet file from ingest.py and write it into a raw_* table with pandas + SQLAlchemy.
3. Break things on purpose, then fix them: stop and restart with docker compose down and with down -v, change the host port to one that’s already in use, and run load.py before the database is healthy.  

## Day 20: Tooling + modeling  

### Tasks  
1. Write docker-compose.yml with a postgres:16 service: env vars for user/password/db, port 5432, a named volume, and ./sql mounted to /docker-entrypoint-initdb.d/.  
2. In sql/01_schema.sql, create raw_* (data as it landed), 2–3 dim_* tables and one fact_* table, with PK/FK constraints.  
3. Write load.py. It reads your Week 2 Parquet into raw_* (pandas + SQLAlchemy to_sql), then runs INSERT … SELECT to fill the dims and then the fact.  
4. Finish line: after docker compose down -v && docker compose up -d && python load.py, a join from fact to every dim returns rows. Commit it.  

## Day 21: Tooling + modeling  

A **star schema** has one central **fact table** and several **dimension tables** around it. Each row in fact table is one measureable event at a stated grain, holding numeric measures plus foreign keys. Dimension tables hold the descriptive "who/what/when/where" attributes you filter and group by.  

### Tasks  
1. Run docker compose down -v, then docker compose up -d and your load script, and time how long the rebuild takes from scratch.  
2. Export your star schema diagram (dbdiagram.io, draw.io or Mermaid) to the repo, with the grain written on it.  
3. Write a README note covering what you built, the run steps, what broke and what you learned.  
4. Commit, push, and tick “Week 3” in the plan’s progress checklist. ✅ You’re done when a fresh git clone plus the README steps gives you loaded tables in under 15 minutes.  

## Day 22: Cloud warehouse  
Understand ETL vs ELT  
ETL because old warehouses had expensive storage and compute.  
ELT because transformation happen inside the warehouse, with cheap columnar storage and elastic compute, raw data stays untouched for re-transformation whenever business logic changes.  

### Tasks  
Take parquet output from `ingest.py` and build it both ways in DuckDB  
1. **ETL**: clean data in pandas (rename columns, cast types, drop nulls) then load it as `etl_clean`.  
2. **ELT**: load parquet file into `raw_data`, then write one SQL `CREATE TABLE elt_clean AS SELECT ...` that does the same cleaning  

## Day 23: Cloud warehouse  
A row store (Postgres, CSV) keeps each record together, which suits fecthing or updating one order at a time (OLTP). A column store (BigQuery, Snowflake, DuckDB, Parquet files) keeps each column together, so `SELECT AVG(fare) FROM trips` reads only the `fare` column and skips the rest. Columns hold values of one type, often repeated, so they compress very well. Parquet also keeps min/max stats per row group, which lets engines skip whole chunks of a file.  

### Tasks  
1. pip install duckdb and download one month of NYC TLC yellow taxi data (Parquet).  
2. In DuckDB, export it to CSV with COPY ... TO 'trips.csv'. Compare the two file sizes.  
3. Time SELECT AVG(fare_amount) FROM '<file>' and SELECT * FROM '<file>' LIMIT 1000000 on both files (.timer on).  
4. Run SELECT * FROM parquet_metadata('trips.parquet') and find the row groups, compression codec and min/max stats.  
Done when: you have a 4-line table (size, aggregate time, full-scan time, compression) in week4/notes.md.  

## Day 24: Cloud warehouse  
Partitioning and clustering  
Partitioning splits a table into separate chunks by one column. If a query filters on that column, the engine reads only the matching partitions (partition pruning).  
Clustering sorts the data inside each partition by up to a few columns, so filters on those columns skip blocks too.  

### Tasks  
Make two copies of your raw table: one plain, and one partitioned by date column and clustered by a column you often filter on (`PARTITION BY DATE(ts) CLUSTER BY ...`). If you're on DuckDB, write the second copy as Parquet with `PARTITION BY (year, month)` instead.  
Run the same query on both copies: a filter on one day plus a filter on the cluster column. Note the bytes processed (BigQuery query details) or the run time and files read (DuckDB EXPLAIN ANALYZE)  

## Day 25: Cloud warehouse  
Most cloud warehouses charge for **compute** (bytes scanned on demand, or credits/slots per second) and **storage** (GB per month, cheaper once data goes "long-term").  
What lowers cost is selecting only the columns you need, filtering on partition columns, and clustering.  
Snowflake bills warehouse uptime, so auto-suspend matters more.  

### Tasks  
Use raw table loaded and the partitioned copy from yesterday. Run these 4 queries and write down the bytes processed for each. In BigQuery, use the dry-run estimate or Job Info. In DuckDB, use `EXPLAIN ANALYZE` plus the time taken.  
1. SELECT * on the unpartitioned table  
2. 2 columns only, same table  
3. 2 columns + a one-day date filter, unpartitioned  
4. Same as #3 on the partitioned table  
Then set a guardrail. In BigQuery, set **maximum bytes billed** limit. Snowflake, set auto-suspend to 60s.  

## Day 26: Cloud warehouse  
If you wrap the column in a function, compare it to a subquery, or don't filter on it at all, the engine scans the whole table again.  
Clustering sorts the data inside each partition, so filters on other columns get cheaper too.  

### Tasks  
1. Create two copies of your raw table: one unpartitioned, one partitioned by day on your timestamp column. In BigQuery use PARTITION BY DATE(ts). In DuckDB, write Hive-partitioned Parquet with COPY … (PARTITION_BY (dt)).  
2. Run the same 3 queries on both copies: one filtering a single day, one filtering a 7-day range, and one with no date filter. Write down the bytes processed (BigQuery's dry run shows this) or the run time (DuckDB's EXPLAIN ANALYZE).  
3. Debug one: rewrite the single-day query so pruning stops working, for example WHERE FORMAT_DATE('%Y-%m', DATE(ts)) = '2026-11' or WHERE CAST(ts AS STRING) LIKE '2026-11-2%'. Confirm the scan jumps back up, then fix the filter.  

## Day 27: Cloud warehouse  

### Tasks  
1. Load your Week 2–3 data as raw_<name> tables, keeping the columns as they are (this is the "L" of ELT).  
2. Make a second copy partitioned by your main date column, and cluster it on one filter column if your warehouse supports that.  
3. Run the same date-filtered query on both copies. Write down the bytes processed, or the time and files read in DuckDB.  
4. Commit load_warehouse.sql/.py plus a rough partitioning.md that shows the two numbers side by side.  

## Day 28: Cloud warehouse  

### Tasks  
1. Make sure the raw tables load cleanly from one script or command, and commit them to your repo.  
2. Run the same date-filtered query on the partitioned and unpartitioned tables. Record the bytes scanned and the run time for each (BigQuery's query details, or EXPLAIN ANALYZE in DuckDB).  
3. Add week4/README.md with three short sections: What I built, What broke, What I learned. Include a small table of your before/after numbers.  
4. Tick "Week 4 — Raw data in a warehouse" in your plan's progress checklist.  

## Day 29: Transform with dbt  
A dbt model is just a `SELECT` statement saved as a `.sql` file. dbt turns it into a view or table in your warehouse. *Sources* (declared in a `.yml` file) name the raw tables. You read them with `{{ source('raw', 'trips') }}` and you read other models with `{{ ref('stg_trips') }}`. Those two functions tell dbt how the models depend on each other, so it builds them in the right order and can draw the lineage graph.  

### Tasks  
1. pip install dbt-core plus the adapter for your Week 4 warehouse (dbt-duckdb, dbt-bigquery or dbt-snowflake), then run dbt init.  
2. Set up profiles.yml and check the connection with dbt debug.  
3. Declare your Week 4 raw tables in models/staging/sources.yml.  
4. Write stg_<table>.sql: select from source(), rename columns to snake_case and cast the types.  
5. Write a second model that uses ref('stg_<table>') to do one simple aggregate.  

## Day 30: Transform with dbt  
Staging models sit 1:1 on top of your sources. They only rename, cast types and do light cleaning, and they're usually views named `stg_<source>__<table>`. Intermediate models(`int_`) join and reshape staging models into building blocks. Marts are the finished fact and dimension tables (`fct_`, `dim_`) that analysts query. Each layer only `ref()` the layer below it, so if a source changes you fix it in one place.  

### Tasks  
1. Create models/staging/, models/intermediate/ and models/marts/ folders.  
2. Write 2 staging models on your raw tables that rename columns to snake_case, cast dates and timestamps, and drop junk columns.  
3. Write 1 int_ model that joins them.  
4. Write 1 mart (fct_ or dim_) on top of the int_ model.  
5. In dbt_project.yml, materialise staging as views and marts as tables.  

## Day 31: Transform with dbt  
dbt data test is a SQL query that returns the rows breaking a rule.  
**Generic** tests are reusable checks you declare in YAML on a column: `unique`, `not_null`, `accepted_values` and `relationships`, the last of which checks foreign keys between a fact and a dimension.  
**Singular** tests are one-off `.sql` files in `tests/` for business rules, such as "fare is never negative".  

### Tasks  
1. In your staging model's .yml, add unique + not_null to its primary key and accepted_values to one categorical column.  
2. On your fact model, add a relationships test pointing each foreign key at its dimension.  
3. Write one singular test in tests/ for a business rule in your data.  
4. Run dbt test. Then deliberately break one rule (for example, remove a value from accepted_values) and watch it fail. Run dbt test --store-failures and query the table it creates to see the bad rows.  

## Day 32: Transform with dbt  
With `materialized='incremental'`, the first run builds the full table. Later runs insert or merge only the rows your filter picks out. Inside `{% if is_incremental() %}` you add a `WHERE` clause comparing source timestamp to `(select max(...) from {{ this }})`. Setting a `unique_key` turns appends into upserts, so rerunning doesn't create duplicates. `dbt run --full-refresh` rebuilds the table from scratch when logic changes  

### Tasks  
1. Convert your biggest fact model to incremental, with a unique_key and an is_incremental() filter on a loaded-at/event timestamp.  
2. Run dbt run -s <model> and record the row count.  
3. Insert ~10 new rows (and update 1 existing row) in the raw table, then run again.  
4. ✅ Finish line: the row count goes up by exactly 10, the updated row shows its new value, there are no duplicates (count(*) = count(distinct key)), and dbt test passes.  

## Day 33: Transform with dbt  

Every dbt error comes from one of a few stages:
- **connection** (profiles.yml)  
- **parsing** (YAML or Jinja)  
- **dependency/compile** (a bad `ref()` or `source()`)  
- **runtime SQL** (warehouse rejects the compiled query)  
Debug with `dbt debug`, the compiled SQL in `target/compiled/` and `logs/dbt.log` 

### Tasks  
1. Misspell the ref() name in one model  
2. Break the indentation in a schema.yml  
3. Use a column in a model that doesn't exist  
4. Add a unique test to a column that has duplicates, then look at the failing rows with dbt test --store-failures  
5. Change your profile's database name and run dbt debug  

## Day 34: Transform with dbt  
Three layers to a dbt project  
1. **Staging** - one model per source table: rename, cast and clean columns  
2. **Intermediate** - reusable joins and logic  
3. **Marts** - fact and dimension tables  

### Tasks  
1. Declare your raw tables in models/staging/_sources.yml.  
2. Write at least 2 stg_ models, 1 int_ model, and a mart with 1 fact_ and 1 dim_ model (5+ models in total).  
3. Add tests in YAML: unique and not_null on every primary key, plus one relationships test from the fact table to a dimension.  
4. Run dbt build.  

## Day 35: Transform with dbt  
Write a `description:` for each model and column in YAML files. `dbt docs generate` then turns those descriptions, tests and the `ref()/source()` graph into a catalog site, and `dbt docs serve` opens it with a lineage graph running from sources through staging to marts.  

### Tasks  
1. Fill any gaps so you have at least 5 models across staging → marts, with unique/not_null tests on every primary key and at least one relationships test from a fact to a dimension.  
2. Add descriptions to every mart model and its key columns.  
3. Run dbt build until it passes, then run dbt docs generate && dbt docs serve. Screenshot the lineage graph.  
4. Add a README.md with three short sections: what you built, what broke, what you learned. Include the screenshot, push to GitHub, and tick "Week 5 — dbt project with tests" in your plan.  

## Day 36: Orchestration (Airflow)  
DAG (Directed acyclic graph) is a Python file that lists tasks and the order they run in, using `>>` for "then". Scheduler reads your `dags/` folder, starts a *DAG run* for each schedule interval, and works run each *task instance*.  

### Tasks  
1. Follow the official "Running Airflow in Docker" quick start (docker-compose.yaml + docker compose up) and open the UI at localhost:8080.  
2. Add dags/hello_pipeline.py with three tasks, extract → load → transform. Each one is a BashOperator or @task that just echoes its name and the run's logical date ({{ ds }}). Set schedule="@daily" and catchup=False.  
3. ✅ You're done when the DAG shows in the UI, you trigger it by hand, all three boxes turn green, and you can find {{ ds }} printed in a task log.  

## Day 37: Orchestration (Airflow)  
Each scheduled DAG run covers a **data interval**. A `@daily` run for 5 Dec starts only after that day ends, just after midnight on 6 Dec. Its logical date (`{{ ds }}`) is 2026-12-05, the start of the interval, not the time it actually ran. `start_date` and `catchup` decide whether Airflow also creates runs for past intervals it missed. Build your tasks around the interval instead of "now", and every run stays reproducible.  

### Tasks  
1. Take yesterday's DAG and set schedule="@daily", start_date = 7 days ago, catchup=True. Set catchup yourself, because the default changed in Airflow 3.  
2. Add a task that logs {{ ds }}, {{ data_interval_start }} and {{ data_interval_end }}.  
3. Change your ingest step to take ds as a parameter and write raw/<ds>.parquet instead of a file named after today.  
✅ Done when: the grid view shows 7 green runs, and you have 7 Parquet files, each named after the date of its run.  

## Day 38: Orchestration (Airflow)  
A backfill runs DAG for past dates, to load history or repair an outage. It only works if each run processes *its own* date, so tasks should use Airflow's `logical date` (or `{{ ds }}`, the same date as YYYY-MM-DD) and never `datetime.now()`.  

### Tasks  
1. In a @daily DAG, pass {{ ds }} to your ingest task. Have it fetch that day's data and write raw/{{ ds }}.parquet. If your API has no history, write a small sample file containing the date.  
2. Remove any now() or today() that decides which data is loaded.  
3. Backfill 1–5 Dec from inside your Airflow container (Airflow 3):  
```
airflow backfill create --dag-id YOUR_DAG \
  --from-date 2026-12-01 --to-date 2026-12-05 \
  --reprocess-behavior none --max-active-runs 1
```  
4. Run it again with --reprocess-behavior completed and compare the runs in the UI.  

## Day 39: Orchestration  
A task is *idempotent* if running it once or five times for the same date leaves the same result. Plain `INSERT`s break this, because every retry adds duplicates. The usual fix is delete that date's rows and insert them again in one transaction, using the run's date (`{{ ds }}`) and never `today()`. Then a backfill, which runs the DAG for past dates, is safe to repeat.  

### Tasks  
1. Pass {{ ds }} into your ingest and load tasks so each run handles one date. If your API has no history, use a small CSV with a date column.  
2. In the load, run DELETE … WHERE <date column> = <run date>, then INSERT, in one transaction.  
3. Set the DAG's start_date to 1 Dec 2026 or earlier and unpause it. Then backfill (Airflow 3 syntax):  
```
airflow backfill create --dag-id YOUR_DAG \
  --from-date 2026-12-05 \
  --to-date 2026-12-07 \
  --reprocess-behavior completed
```
4. Save the row count per date. Once the backfill finishes, run the same command again and compare.  

## Day 40: Orchestration  

### Tasks  
1. Make your load task use {{ ds }} and replace that day's rows (DELETE WHERE date = ds, then INSERT).  
2. Set retries=2 and retry_delay=1 min. Add a line that raises an exception on the first try, watch it retry in the UI, read the task log, then remove the line.  
3. Backfill 3 past dates with airflow dags backfill -s <d1> -e <d3> <dag_id>.  
4. Clear those 3 runs and run them again.  

## Day 41: Orchestration  

### Tasks  
1. Create `dags/daily_pipeline.py` with `schedule="@daily"`, `catchup=False`, and `default_args={"retries": 2, "retry_delay": timedelta(minutes=1)}`.  
2. Add three tasks: ingest runs your ingest.py --date {{ ds }}, load deletes then inserts that date's rows in your warehouse, and dbt_build runs dbt build through a BashOperator. Chain them with ingest >> load >> dbt_build.  
3. Force a failure: make load raise an error when an env var such as FAIL_LOAD=1 is set. Trigger the DAG and watch it retry and then fail.  
4. Unset the variable, clear the failed task, and confirm the run goes green.  
5. Trigger the same date a second time and check that the row counts don't change.  

## Day 42: Orchestration  

### Tasks  
1. Force a failure: make the ingest task raise an exception. Check that it retries, then shows red. Remove the exception, clear the task in the UI and confirm the run goes green.  
2. Rerun one past date with airflow dags backfill (or clear that day's run). Then run SELECT date, COUNT(*) … GROUP BY date and confirm that date's row count didn't change.  
3. Commit the DAG and add a README section on what you built, what broke and what you learned.  
4. Tick "Week 6 — Scheduled Airflow DAG" in the doc's progress checklist.  

## Day 43: Batch at scale with Spark  
Spark splits a dataset into **partitions** and hands them to **executors**, which work in parallel. A **driver** program plans the work and coordinates it. A PySpark DataFrame looks like a pandas one, but it's really a plan for distributed work: nothing runs until an action such as `count()`or `show()`. Each action becomes a job, which Spark breaks into **stages** and **tasks**, on task per partition.  

### Tasks  
1. In a new venv, run pip install pyspark. You also need Java 17 or newer, so check with java -version.  
2. Download 1–3 months of NYC TLC yellow taxi Parquet files.  
3. Write spark_intro.py that:  
  - starts a SparkSession with local[*]  
  - reads the Parquet files  
  - prints printSchema(), the row count and df.rdd.getNumPartitions()  
  - shows the top 10 PULocationIDs by trip count, with average fare_amount  
4. While the script runs, open the Spark UI at http://localhost:4040. To keep it open long enough, add input() at the end of the script.  

## Day 44: Batch at scale with Spark  
Methods like `filter`, `select`, `withColumn`, `groupBy` and `join` are *transformations*. They return straight away and only add steps to a logical plan. Methods like `count`, `show`, `collect`, and `write` are *actions*. An action makes the Catalyst optimizer turn the plan into a physical plan and run it as jobs and stages. Because Spark sees the whole plan before running anything, it can push filters down into the Parquet scan, drop columns you never use, and combine steps.  

### Tasks  
In a PySpark notebook, load a month or two of NYC TLC yellow-taxi Parquet:  
1. Chain 4–5 transformations: filter on trip_distance > 0, add a tip_pct column, select a few columns, then groupBy("PULocationID") and average tip_pct. Time each cell. They should all return instantly.  
2. Run .explain(True) and look for PushedFilters and the reduced ReadSchema in the Parquet scan.  
3. Call .count(), then .show(). Open the Spark UI at localhost:4040 and note how many jobs and stages each action started.  
4. Add .cache(), run two actions again and compare the times.  

## Day 45: Batch at scale with Spark  
DataFrame is split into partitions, each one processed by one task on one core.  
`repartition(n)` or `repartition(col)` does a full shuffle to rebalance the data.  
`coalesce(n)` only merges existing partitions, with no shuffle, so it's cheap but can leave them uneven.  
`partitionBy("col")` on write sets the folder layout on disk, not in-memory split  

### Tasks  
1. Load it and print df.rdd.getNumPartitions(). Note spark.sql.files.maxPartitionBytes.  
2. Run the same groupBy(...).count() three times: as loaded, after repartition(8) and after repartition(200). Time each run and look at the task counts in the Spark UI (localhost:4040).  
3. Write the output three ways: as loaded, then with coalesce(4), then with repartition("pickup_date"). Count the files each one creates.  
4. Write a 5-line note in your repo: partition counts, timings, file counts and which setup you'd pick.  

## Day 46: Batch at scale with Spark  
When joining 2 large DataFrames, Spark uses a *sort-merge join*: shuffles both sides across the network so rows with matching keys end up on the same executor, then sorts and merges them.  
If one side is small, a *broadcast hash join* sends a full copy of it to every executor, so big table never moves.  
Spark broadcasts automatically below `spark.sql.autoBroadcastJoinThreshold`, and Adaptive Query Execution (AQE) can switch strategies at runtime. Skewed keys, where one key holds most of the rows, are the other common cause of slow joins.  

### Tasks  
1. Load your big trips dataset and the small taxi zone lookup CSV (or any small dimension table).  
2. Turn off the automatic help: spark.sql.adaptive.enabled=false and spark.sql.autoBroadcastJoinThreshold=-1.  
3. Join trips to zones on the pickup location ID, run .explain() and then .count(), and time it. Look for SortMergeJoin and two Exchange steps.  
4. Rerun the join with broadcast(zones) from pyspark.sql.functions. Confirm the plan shows BroadcastHashJoin, then time it again.  
5. Compare the shuffle read/write numbers for both runs in the Spark UI (localhost:4040).  

## Day 47: Batch at scale with Spark  
Shuffle happens when Spark has to move rows between partitions, for example in a `join`, `groupBy` or `distinct`. In the Spark UI it shows up as an `Exchange` in the plan and as a stage boundary.  
Shuffles are expensive:  
- data goes to disk and across the network
- default 200 shuffle partitions can be far too many or too few for your data  
- skewed keys leave one task running long after the rest have finished  
The usual fixes are:  
- broadcast the small side of a join  
- filter and select columns before the shuffle  
- tune spark.sql.shuffle.partitions  
- let Adaptive Query Execution (AQE) coalesce partitions and split skewed ones  

### Tasks  
1. Write a join plus a groupBy aggregation. Set spark.sql.adaptive.enabled=false and spark.sql.autoBroadcastJoinThreshold=-1. Run it, time it, and save the output of .explain().  
2. Open the Spark UI at localhost:4040 → SQL/Stages. Note the shuffle read/write sizes and the slowest task's time against the median.  
3. Fix it: add broadcast() on the zone table, move filters and column selection earlier, and turn AQE back on.  
4. Rerun the job. The finish line: a second .explain() showing BroadcastHashJoin with one fewer Exchange, and a short before/after note (runtime and shuffle MB) saved in your repo.  

## Day 48: Batch at scale with Spark  
`df.write.partitionBy("year","month").parquet(path)` writes one folder per partition value (`year=2024/month=03/`). A query that filters on those columns can skip whole folders (partition pruning). Each Spark task writes its own file into every partition it touches, so too many tasks gives you thousands of tiny files. Call `repartition("year","month")` before the write so each partition ends up with a few large files. Avoid partitioning on high-cardinality columns like IDs or timestamps  

### Tasks  
1. Read the multi-GB dataset from this week (e.g. NYC taxi trips).  
2. Clean it: cast types, drop bad rows, and derive year and month from the pickup time.  
3. Add one aggregation or join, such as daily trips and revenue by zone.  
4. Run repartition("year","month"), then write Parquet with partitionBy("year","month") and mode("overwrite").  
5. Read the output back and filter on a single month. In .explain(), confirm that PartitionFilters appears.  

## Day 49: Batch at scale with Spark  
Each Spark task writes its own file for every partition value it holds, so `partitionBy("date")` can leave with thousands of tiny files that are slow to read. Running `df.repartition("date")` first groups each date's rows together at the cost of one shuffle. Reruns have a trap too: by default, `mode("overwrite")` wipes the whole output folder. Adding `.option("partitionOverwriteMode", "dynamic")` replaces only the partitions you're writing.  

### Tasks  
1. Finish the job so one command reads the raw data, transforms it and writes partitioned Parquet (30 min).  
2. Run it twice. Then rerun it for a single date with dynamic overwrite on (10 min).  
3. Write a short README note: what you built, what broke and what you learned. Include the slow shuffle you fixed, with before/after times (15 min).  
4. Push to GitHub and tick Week 7 in the plan's checklist (5 min).  

## Day 50: Object Storage  
Object storage (S3, GCS) keeps whole files as *objects* in a *bucket*, each found by a *key* such as `bronze/trips/ingest_date=2026-12-19/part-0.parquet`. The folders are just key prefixes.  

### Tasks  
1. Follow DuckDB's SeaweedFS guide to start it in Docker, create a bucket called lake, and add the DuckDB secret.  
2. Take Parquet data from an earlier week and write it with:  
`COPY my_table TO 's3://lake/bronze/trips' (FORMAT parquet, PARTITION_BY (your_date_col));`  
Use a column with few distinct values, such as day or month.  
3. Read it back with read_parquet('s3://lake/bronze/trips/**/*.parquet', hive_partitioning = true). Filter on one partition and run EXPLAIN ANALYZE.  

## Day 51: Object Storage  
Plain parquet files in a lake have no transactions, so a job that fails midway can leave readers with partial data. Delta Lake fixes this with a `_delta_log` folder: each commit is a JSON file listing which data files were added or removed. Files are never edited in place; a delete writes new files and marks the old ones as removed, which is what makes time travel possible. Iceberg reaches the same goal with snapshots and manifest files instead of a JSON log.  

### Tasks  
1. pip install deltalake pandas pyarrow  
2. Write it with write_deltalake("lake/trips", df), then write a second batch with mode="append".  
3. Delete some rows: DeltaTable("lake/trips").delete("fare < 5") (use your own column).  
4. Open the newest JSON file in lake/trips/_delta_log and find the add and remove entries.  
5. Load DeltaTable("lake/trips", version=0), then versions 1 and 2, and compare row counts.  
6. Append a batch with text in a numeric column and read the error.  

## Day 52: Lakes and Lakehouses  
Table formats. Delta Lake and Apache Iceberg turna  folder of Parquet files into a real table with transactions and history.  
Plain Parquet files in a bucket have no idea which files belong to the table. If a write fails halfway, readers can see half-written data, and updates mean rewriting whole files by hand. A table format adds a metadata layer on top. For Delta Lake that is the `_delta_log/` folder of JSON commits. It records which files make up each version of the table. That one layer gives you ACID writes, schema enforcement, MERGE/UPDATE/DELETE, and "time travel" to older versions. Iceberg solves the same problem with metadata files and manifests in a tree, which makes it strong for very large tables and for use across many engines.  

### Tasks  
1. pip install deltalake pandas (this is delta-rs, so no Spark is needed), or use delta-spark with your Week 7 PySpark setup.  
2. Write a small DataFrame from your Week 2 API data as a Delta table in lake/demo/. That is version 0.  
3. Append new rows (v1), then overwrite with a filtered set (v2). Try writing a column with the wrong type and watch it get rejected.  
4. Open each JSON file in _delta_log/ and note which Parquet files each commit adds and removes.  
5. Time travel: read the table at version 0 and at the latest version, and print both row counts.  

## Day 53: Lakes and Lakehouses  
Medallion pattern, which turns raw files into tables in 3 layers, bronze, silver and gold  
- Bronze holds the raw data exactly as it arrived, plus ingestion metadata such as load time and source file. Because nothing is thrown away, you can always replay it.  
- Silver is the cleaned version: correct types, duplicates removed, bad rows filtered out, and records joined into proper entities.  
- Gold holds business-ready aggregates that a dashboard or analyst actually queries.  
- Each layer only reads from the layer before it. Rebuilding silver or gold should never mean going back to the source system.  

### Tasks  
Use your Week 7 data, or any CSV/JSON you have, with PySpark + Delta Lake or with deltalake (delta-rs) + DuckDB.
1. Bronze: read the raw files and add _ingested_at and _source_file columns. Write them to a bronze/ Delta table in append mode.  
2. Silver: cast the types, drop nulls in key columns and deduplicate on the business key. Write the result to silver/ using MERGE (upsert), not append.  
3. Gold: build one daily aggregate, for example trips or revenue per day. Write it to gold/ with overwrite.  

## Day 54: Lakes and Lakehouses  
Debug bronze, silver step: make it re-runnable without duplicates and safe against schema drift  
Silver tables are usually built with `MERGE` (upsert): match on a key, update the rows that exists, insert new ones. Running it twice should change nothing. Two things normally break it:  
- duplicate keys in source batch. Delta fails with a "multiple source rows matched" error  
- new column showing up in bronze, which the merge rejects  unless schema evolution is turned on  

### Tasks  
1. Add a bronze batch that has 2 duplicate keys and 1 new column.  
2. Run your silver job. Note the error, or count the duplicate rows if it ran.  
3. Fix it: dedupe the source by key, keeping the latest row (row_number() over the key, ordered by ingest time). Then enable schema evolution and re-run.  
4. Run the job a second time and check with DESCRIBE HISTORY.  
✅ Done when: silver has exactly one row per key, the new column is there, and the second run changed 0 rows.  

## Day 55: Lakes and Lakehouses  
In medallion lakehouse, each layer has its job  
- Bronze holds raw files exactly as they arrived  
- Silver is cleaned, typed and de-duplicated data stored in a table format like Delta or Iceberg  
- Gold holds small, business-ready aggregates.  
Delta and Iceberg give plain Parquet files ACID writes, schema enforcement and time travel through a transaction log.  

### Tasks  
1. Bronze: land the raw files in a bucket (run MinIO in Docker) or in a local lake/bronze/ folder, partitioned by ingest date.  
2. Silver: with PySpark + Delta (or the deltalake Python package), cast types, drop duplicates on a business key, and write a Delta table using MERGE/upsert.  
3. Gold: write one aggregate Delta table, such as a daily count or total per category.  

## Day 56: Lakes and Lakehouses  

### Tasks  
1. Wipe silver and gold, then rebuild both from bronze with one command. Row counts must match your previous run, with no duplicates.  
2. Use Delta or Iceberg time travel to query an older version of one silver table.  
3. Write a README section with a small diagram showing bronze, silver and gold and what each layer guarantees. Add what you built, what broke and what you learned.  
4. Push to your repo and tick Week 8 in the plan's progress checklist.  



