# เกณฑ์การแปลงข้อมูล (Transform Criteria) — Netflix Data Warehouse

เอกสารนี้สรุปเกณฑ์จาก `DESCRIBE` ทั้ง 6 ตารางใน schema `raw` เพื่อส่งต่อให้เพื่อนเขียนโมเดลชั้น `staging` และ `warehouse`

- **กติกาการแปลง**: สิ่งที่ต้องทำกับข้อมูลใน SQL (`models/staging/`, `models/warehouse/`)
- **เงื่อนไขที่ผลลัพธ์ต้องผ่าน**: ตรวจด้วย `dbt test` (`models/warehouse/_warehouse.yml`) และสคริปต์ตรวจจำนวนแถว/ค่าที่คำนวณได้เทียบกับ `raw`

## สรุปตารางต้นทางทั้ง 6 ตาราง

| ตารางใน DuckDB | จำนวนคอลัมน์ | คอลัมน์ทั้งหมดที่เห็นจาก `DESCRIBE` | จุดที่ต้องระวังหลัก |
|---|---|---|---|
| `raw.movie` | 18 | `movie_id`, `title`, `content_type`, `genre_primary`, `genre_secondary`, `release_year`, `duration_minutes`, `rating`, `language`, `country_of_origin`, `imdb_rating`, `production_budget`, `box_office_revenue`, `number_of_seasons`, `number_of_episodes`, `is_netflix_original`, `added_to_platform`, `content_warning` | ตัวเลข/จำนวนตอนเป็น `DOUBLE`/`BIGINT`, `added_to_platform` เป็น `DATE`, ทุกคอลัมน์ `null = YES` |
| `raw.recommendation_log` | 11 | `recommendation_id`, `user_id`, `movie_id`, `recommendation_date`, `recommendation_type`, `recommendation_score`, `was_clicked`, `position_in_list`, `device_type`, `time_of_day`, `algorithm_version` | `recommendation_score` เป็น `DOUBLE` (มีค่าว่าง), `position_in_list` เป็น `BIGINT`, `was_clicked` เป็น `BOOLEAN` |
| `raw.review` | 12 | `review_id`, `user_id`, `movie_id`, `rating`, `review_date`, `device_type`, `is_verified_watch`, `helpful_votes`, `total_votes`, `review_text`, `sentiment`, `sentiment_score` | `helpful_votes`, `total_votes`, `sentiment_score` เป็น `DOUBLE`, `rating` เป็น `BIGINT` |
| `raw.watch_history` | 12 | `session_id`, `user_id`, `movie_id`, `watch_date`, `device_type`, `watch_duration_minutes`, `progress_percentage`, `action`, `quality`, `location_country`, `is_download`, `user_rating` | `watch_duration_minutes`, `progress_percentage` เป็น `DOUBLE`, `user_rating` เป็น `BIGINT` |
| `raw.user` | 16 | `user_id`, `email`, `first_name`, `last_name`, `age`, `gender`, `country`, `state_province`, `city`, `subscription_plan`, `subscription_start_date`, `is_active`, `monthly_spend`, `primary_device`, `household_size`, `created_at` | `age`, `monthly_spend`, `household_size` เป็น `DOUBLE`, `created_at` เป็น `TIMESTAMP` |
| `raw.search_log` | 11 | `search_id`, `user_id`, `search_query`, `search_date`, `results_returned`, `clicked_result_position`, `device_type`, `search_duration_seconds`, `had_typo`, `used_filters`, `location_country` | `results_returned`, `clicked_result_position` เป็น `BIGINT`, `search_duration_seconds` เป็น `DOUBLE` |

## เกณฑ์ร่วมของทุกชั้น

| ชั้น | กติกาการแปลง | เงื่อนไขที่ต้องผ่าน |
|---|---|---|
| `raw` | โหลดเหมือนไฟล์ CSV ต้นทางทุกคอลัมน์ ไม่แก้ ไม่กรอง (`null = YES`) | จำนวนแถวเท่ากับไฟล์ CSV ต้นทาง |
| `staging` | ชื่อคอลัมน์ `snake_case` ตัวพิมพ์เล็ก · จัดชนิดข้อมูลให้ตรง · คง `NULL` ตามจริง · ไม่ JOIN ไม่คำนวณสรุป | คีย์หลัก `unique` + `not_null` · จำนวนแถวเท่ากับ `raw` (ยกเว้นตารางที่ตัดแถวซ้ำ) |
| `warehouse` | Dimension มี `…_key` + `…_id` + `insertion_timestamp` · Fact ระบุ grain และ FK ชัด | `…_key` และ `…_id` `unique` + `not_null` · FK ชี้ไป Dimension ได้ครบ |

## รายการที่เพื่อนต้องแก้ในชั้น `staging` (แยกตามทั้ง 6 ตาราง)

### 1. `stg_movies` (จาก `raw.movie` — 18 คอลัมน์)
- `release_year` (`BIGINT`): ตรวจค่าว่างและช่วงปีที่ผิดปกติ
- `duration_minutes`, `number_of_seasons`, `number_of_episodes` (`DOUBLE`): ตรวจว่ามีทศนิยมจริงไหม ถ้าไม่มีให้ cast เป็น `INTEGER` (ระวัง `NaN`/ค่าว่างจาก CSV)
- `production_budget`, `box_office_revenue` (`DOUBLE`): ตรวจหน่วย/สกุลเงิน และ cast เป็น `DECIMAL` หากใช้คำนวณการเงิน
- `added_to_platform` (`DATE`), `is_netflix_original` / `content_warning` (`BOOLEAN`): ตรวจ `NULL` แฝงก่อนกรองหรือรวม
- คีย์หลัก: `movie_id` (`unique`, `not_null`)

### 2. `stg_recommendation_logs` (จาก `raw.recommendation_log` — 11 คอลัมน์)
- `recommendation_score` (`DOUBLE`): คง `NULL` ไว้ตามจริง (ห้ามเติม `0` มั่วๆ) และตรวจช่วงคะแนน
- `position_in_list` (`BIGINT`): ตรวจค่าติดลบ/ลำดับผิดปกติ และ `NULL`
- `recommendation_date` (`DATE`), `was_clicked` (`BOOLEAN`): ตรวจ `NULL` แฝง
- คีย์หลัก: `recommendation_id` (`unique`, `not_null`)

### 3. `stg_reviews` (จาก `raw.review` — 12 คอลัมน์)
- `rating` (`BIGINT`): ตรวจช่วงคะแนนและ `NULL`
- `helpful_votes`, `total_votes` (`DOUBLE`): ตรวจว่ามีทศนิยมไหม ถ้าเป็นจำนวนนับให้ cast เป็น `INTEGER` และตรวจว่า `helpful_votes <= total_votes`
- `sentiment_score` (`DOUBLE`), `review_text` (`VARCHAR`): คง `NULL` ของรีวิวที่ไม่มีข้อความและตรวจช่วงคะแนน
- `review_date` (`DATE`), `is_verified_watch` (`BOOLEAN`): ตรวจ `NULL` แฝง
- คีย์หลัก: `review_id` (`unique`, `not_null`)

### 4. `stg_watch_history` (จาก `raw.watch_history` — 12 คอลัมน์)
- `watch_duration_minutes`, `progress_percentage` (`DOUBLE`): ตรวจค่าติดลบและขอบเขต `progress_percentage`
- `user_rating` (`BIGINT`): คง `NULL` หากยังไม่ให้คะแนน และตรวจช่วงคะแนน
- `watch_date` (`DATE`), `is_download` (`BOOLEAN`): ตรวจความสอดคล้องกับ `action`
- คีย์หลัก: `session_id` (`unique`, `not_null`)

### 5. `stg_users` (จาก `raw.user` — 16 คอลัมน์)
- `age`, `household_size` (`DOUBLE`): ตรวจค่าผิดปกติ/ติดลบ แล้ว cast เป็น `INTEGER` (คง `NULL` ถ้าว่าง)
- `monthly_spend` (`DOUBLE`): พิจารณา cast เป็น `DECIMAL` และตรวจค่าติดลบ
- `subscription_start_date` (`DATE`), `created_at` (`TIMESTAMP`): ตรวจ timezone และค่าว่าง
- `is_active` (`BOOLEAN`): ตรวจ `NULL` แฝง
- คีย์หลัก: `user_id` (`unique`, `not_null`)

### 6. `stg_search_logs` (จาก `raw.search_log` — 11 คอลัมน์)
- `results_returned`, `clicked_result_position` (`BIGINT`): คง `NULL` กรณีไม่คลิกผลลัพธ์ และตรวจค่าติดลบ
- `search_duration_seconds` (`DOUBLE`): ตรวจค่าติดลบ/outlier
- `search_date` (`DATE`), `had_typo`, `used_filters` (`BOOLEAN`): ตรวจ `NULL` แฝง
- คีย์หลัก: `search_id` (`unique`, `not_null`)

## คำสั่งเช็กต้นทางก่อนเริ่มเขียน SQL

```sql
-- 1. raw.movie
SELECT COUNT(*) AS total_rows, COUNT(*) - COUNT(movie_id) AS null_movie_id, COUNT(*) - COUNT(release_year) AS null_release_year, COUNT(*) - COUNT(duration_minutes) AS null_duration_minutes
FROM raw.movie;
SELECT movie_id, COUNT(*) AS n FROM raw.movie GROUP BY movie_id HAVING COUNT(*) > 1;

-- 2. raw.recommendation_log
SELECT COUNT(*) AS total_rows, COUNT(*) - COUNT(recommendation_id) AS null_recommendation_id, COUNT(*) - COUNT(recommendation_score) AS null_recommendation_score, COUNT(*) - COUNT(position_in_list) AS null_position_in_list
FROM raw.recommendation_log;
SELECT recommendation_id, COUNT(*) AS n FROM raw.recommendation_log GROUP BY recommendation_id HAVING COUNT(*) > 1;

-- 3. raw.review
SELECT COUNT(*) AS total_rows, COUNT(*) - COUNT(review_id) AS null_review_id, COUNT(*) - COUNT(rating) AS null_rating, COUNT(*) - COUNT(helpful_votes) AS null_helpful_votes, COUNT(*) - COUNT(total_votes) AS null_total_votes
FROM raw.review;
SELECT review_id, COUNT(*) AS n FROM raw.review GROUP BY review_id HAVING COUNT(*) > 1;

-- 4. raw.watch_history
SELECT COUNT(*) AS total_rows, COUNT(*) - COUNT(session_id) AS null_session_id, COUNT(*) - COUNT(watch_duration_minutes) AS null_watch_duration_minutes, COUNT(*) - COUNT(progress_percentage) AS null_progress_percentage, COUNT(*) - COUNT(user_rating) AS null_user_rating
FROM raw.watch_history;
SELECT session_id, COUNT(*) AS n FROM raw.watch_history GROUP BY session_id HAVING COUNT(*) > 1;

-- 5. raw.user
SELECT COUNT(*) AS total_rows, COUNT(*) - COUNT(user_id) AS null_user_id, COUNT(*) - COUNT(age) AS null_age, COUNT(*) - COUNT(monthly_spend) AS null_monthly_spend, COUNT(*) - COUNT(household_size) AS null_household_size
FROM raw.user;
SELECT user_id, COUNT(*) AS n FROM raw.user GROUP BY user_id HAVING COUNT(*) > 1;

-- 6. raw.search_log
SELECT COUNT(*) AS total_rows, COUNT(*) - COUNT(search_id) AS null_search_id, COUNT(*) - COUNT(results_returned) AS null_results_returned, COUNT(*) - COUNT(clicked_result_position) AS null_clicked_result_position, COUNT(*) - COUNT(search_duration_seconds) AS null_search_duration_seconds
FROM raw.search_log;
SELECT search_id, COUNT(*) AS n FROM raw.search_log GROUP BY search_id HAVING COUNT(*) > 1;