# Netflix_data_warehouse By ขอเสียงมิดๆได้บ่
## Member
```
1. นายนพรัตน์ ศรีวงษา          ID: 683020249-4
2. นายสิทธินนท์ เชื้อกุณะ         ID: 683020261-4
3. นางสาวรันตาวดี ศรีตะกร      ID: 683020259-1
4. นางสาวณัฐมล สารมะโน       ID: 683020570-1
5. นายกฤตเมธ เมฆอากาศ       ID: 683020562-0
6. นายศตายุ เตโช             ID: 683020594-7
7. นางสาวปฐมพร จันทะมุด       ID: 683020581-6
8. นายณัฐภัทร ฤาคำหาร         ID: 683020244-4
9. นายนันธ​วัฒน์​ ฉายา​วรรณ       ID: 683020578-5​
```

## Dash Board ติดตามความคืบหน้าของงาน

- [Google Sheet](https://docs.google.com/spreadsheets/d/1a7L-zcYucsfr7P-qljb1lOwSIpPEZo7Ymvm2qCR16Us/edit?usp=sharing)

- [Dashboard](https://script.google.com/a/macros/kkumail.com/s/AKfycbwUj7DCWsIzvWb3PLCiYfB1noQwfsdbt7adzmKIppWmpy6GsLbdzN1a7HwIMRFA2mvd/exec)

## Data structure
โครงสร้างข้อมูลทั้งหมดในโปรเจคครั้งนี้ แบ่งเป็น 3 Schema ดังนี้

<details>
<summary>คลิกเพื่อดูตารางข้อมูล ใน Schema raw</summary>

| ตาราง | คอลัมน์ | จำนวนคอลัมน์ | จำนวน Record |
|---|---|---|---|
| movie | -`movie_id` <br> -`title` <br> -`content_type` <br> -`genre_primary` <br> -`genre_secondary` <br> -`release_year` <br> -`duration_minutes` <br> -`rating` <br> -`language` <br> -`country_of_origin` <br> -`imdb_rating` <br> -`production_budget` <br> -`box_office_revenue` <br> -`number_of_seasons` <br> -`number_of_episodes` <br> -`is_netflix_original` <br> -`added_to_platform` <br> -`content_warning` | `18` | `1040` |
|recommendation_log| -`recommendation_id` <br> -`user_id` <br> -`movie_id` <br> -`recommendation_date` <br> -`recommendation_type` <br> -`recommendation_score`<br> -`was_clicked` <br> -`position_in_list` <br> -`device_type` <br> -`time_of_day` <br> -`algorithm_version`|`11`|`52,000`|
|review|-`review_id`<br> -`user_id`<br> -`movie_id`<br> -`rating`<br> -`review_date`<br> -`device_type`<br> -`is_verified_watch`<br> -`helpful_votes`<br> -`total_votes`<br> -`review_text`<br> -`sentiment`<br> -`sentiment_score`|`12`|`15,450`|
|search_log|-`search_id`<br> -`user_id`<br> -`search_query`<br> -`search_date`<br> -`results_returned`<br> -`clicked_result_position`<br> -`device_type`<br> -`search_duration_seconds`<br> -`had_typo`<br> -`used_filters`<br> -`location_country`|`11`|`26,500`|
|user|-`user_id`<br> -`email`<br> -`first_name`<br> -`last_name`<br> -`age`<br> -`gender`<br> -`country`<br> -`state_province`<br> -`city`<br> -`subscription_plan`<br> -`subscription_start_date`<br> -`is_active`<br> -`monthly_spend`<br> -`primary_device`<br> -`household_size`<br> -`created_at`|`16`|`10,300`|
|watch_history|-`session_id`<br> -`user_id`<br> -`movie_id`<br> -`watch_date`<br> -`device_type`<br> -`watch_duration_minutes`<br> -`progress_percentage`<br> -`action`<br> -`quality`<br> -`location_country`<br> -`is_download`<br> -`user_rating`|`12`|`105,000`|
|Total|`-`|`80`|`210,290`|

</details>