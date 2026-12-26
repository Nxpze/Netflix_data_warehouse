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

## Git workflow
```

┌──────────────┐    Pull Request Version สมบูรณ์         
│              │  ◄─────────────────────────────────────────┐
│     main     │        นพสร้าง PR เพิ่ม บีมเป็นคนรีวิว.           │
│              │        ถ้าบีมอนุมัติ Code ผ่าน บีมก็จะ             │
└──────────────┘        Merge เข้า Main                      │
                                                    ┌──────────────┐
                                                    │              │
                                                    │   main-test  │
                                                    │              │
                                                    └──────────────┘
                                                            ▲
                                                            │
                                                Pull Request│
                                                สร้าง PR เพิ่มนพเป็นคน Review
                                                เผื่อเจอ Conflict เดี่ยวนพจะแก้ให้เสร็จก่อน
                                                Note : ตอนสร้าง PR เขียนรายละเอียดด้วยว่าทำอะไรมาบ้าง
                                                            │
                                                    ┌──────────────┐
                                                    │              │
                                                    │  Dev Branch  │
                                                    │              │
                                                    └──────────────┘
```

### รายละเอียดการทำงาน

- <span style="color: #09ca23; font-weight: bold;">**Dev Branch → main-test**</span>
  - สมาชิกสร้าง `Pull Request` เมื่อทำงานเสร็จ
  - เพิ่มนพเป็น Reviewer
  - หากพบ Conflict ให้แก้ไขก่อน Merge
  - เมื่อผ่านการตรวจสอบจึง Merge เข้า `main-test`

- <span style="color: #0b78d8; font-weight: bold;">**main-test → main**</span>
  - เมื่องานใน `main-test` สมบูรณ์แล้ว นพจะสร้าง `Pull Request`
  - เพิ่มบีมเป็น Reviewer
  - เมื่อผ่านการตรวจสอบและอนุมัติแล้วจึง Merge เข้า `main`


#### <span style="color: #d89a0b; font-weight: bold;">หมายเหตุ :</span>
- ตอนสร้าง `Pull Request` ให้เขียนรายละเอียดด้วยว่าแก้ไขหรือเพิ่มอะไรไปบ้าง
- `main-test` ใช้สำหรับรวมงานและตรวจสอบก่อนนำเข้า main
- `main` เก็บโค้ดเวอร์ชันที่ผ่านการตรวจสอบแล้ว
- `Dev branch` สร้างใหม่เริ่มจาก `main` ทุกครั้งที่เริ่มทำงาน โค้ดจะได้เป็นปัจจุบันที่สุด

## Context Diagram And Level 0

context Diagram และ กราฟ Level 0
แสดงการไหลของข้อมูลในระบบ
- context Diagram
```mermaid
flowchart LR

    %% External Entities
    S["แพลตฟอร์มสตรีมมิง"]
    A["ฝ่ายบริหาร"]
    MKT["ฝ่ายการตลาด"]
    B["ฝ่ายกลยุทธ์ธุรกิจ"]
    C["ฝ่ายคอนเทนต์"]
    P["ทีมผลิตภัณฑ์"]
    AU["ฝ่ายวิเคราะห์ผู้ชม"]

    %% Process (Context มีกล่องเดียว เลข 0)
    P1("0<br/>ระบบคลังข้อมูล<br/>การรับชม")

    %% ข้อมูลเข้าจากแหล่งข้อมูล
    S -->|ข้อมูลการใช้งานผู้ชม| P1

    %% ข้อมูลออก
    P1 -->|รายงานสรุปผู้บริหาร| A
    P1 -->|รายงานสรุปการตลาด| MKT
    P1 -->|การเติบโตรายตลาด| MKT
    P1 -->|แนวโน้มคอนเทนต์รายประเทศ| B
    P1 -->|ความนิยมและช่องว่างเนื้อหา| C
    P1 -->|ผลการแนะนำคอนเทนต์| P
    P1 -->|ตัวชี้วัดตามกลุ่มผู้ชม| AU
    P1 -->|แจ้งเตือนคุณภาพข้อมูล| AU

    %% คำขอจากผู้ใช้
    MKT -->|เงื่อนไขการกรอง| P1
    B -->|เงื่อนไขการกรอง| P1
    AU -->|เงื่อนไขการกรอง| P1

    %% Styles
    style A fill:#2587D8,color:white,stroke:#2587D8,stroke-width:2px
    style B fill:#2587D8,color:white,stroke:#2587D8,stroke-width:2px
    style C fill:#2587D8,color:white,stroke:#2587D8,stroke-width:2px
    style S fill:#2587D8,color:white,stroke:#2587D8,stroke-width:2px
    style MKT fill:#2587D8,color:white,stroke:#2587D8,stroke-width:2px
    style AU fill:#2587D8,color:white,stroke:#2587D8,stroke-width:2px
    style P fill:#2587D8,color:white,stroke:#2587D8,stroke-width:2px
    style P1 fill:#de0a26,color:white,stroke:#de0a26,stroke-width1000px
```
- Level 0
```mermaid
flowchart LR
    %% Styles
    style A fill:#2587D8,color:white,stroke:#2587D8,stroke-width:2px
    style B fill:#2587D8,color:white,stroke:#2587D8,stroke-width:2px
    style C fill:#2587D8,color:white,stroke:#2587D8,stroke-width:2px
    style S fill:#2587D8,color:white,stroke:#2587D8,stroke-width:2px
    style MKT fill:#2587D8,color:white,stroke:#2587D8,stroke-width:2px
    style AU fill:#2587D8,color:white,stroke:#2587D8,stroke-width:2px
    style P fill:#2587D8,color:white,stroke:#2587D8,stroke-width:2px

    style P1 fill:#7020A0,color:white,stroke:#7020A0,stroke-width:2px
    style P2 fill:#7020A0,color:white,stroke:#7020A0,stroke-width:2px
    style P3 fill:#7020A0,color:white,stroke:#7020A0,stroke-width:2px
    style P4 fill:#7020A0,color:white,stroke:#7020A0,stroke-width:2px
    style P5 fill:#7020A0,color:white,stroke:#7020A0,stroke-width:2px
    style P6 fill:#7020A0,color:white,stroke:#7020A0,stroke-width:5px

    style D1 fill:#267238,color:white,stroke:#267238,stroke-width:2px
    style D2 fill:#267238,color:white,stroke:#267238,stroke-width:2px
    style D3 fill:#267238,color:white,stroke:#267238,stroke-width:2px

    %% External Entities
    S["ระบบสตรีมมิ่ง"]
    A["ฝ่ายบริหาร"]
    B["ฝ่ายกลยุทธ์ธุรกิจ"]
    MKT["ฝ่ายการตลาด"]
    C["ฝ่ายคอนเทนต์ "]
    AU["ฝ่ายวิเคราะห์ผู้ชม "]
    P["ทีมผลิตภัณฑ์"]
    
    subgraph Scope ["ขอบเขตระบบ / ขอบเขตการทำงาน"]
    %% นำโหนด Process หรือ Data Store ที่อยู่ในระบบมาใส่ตรงนี้
    P1["1.0 นำเข้าข้อมูล"]
    P2["2.0 ทำความสะอาดข้อมูล"]
    P3["3.0 จัดเก็บเข้าคลัง"]
    P4["4.0 แปลงเป็น Star Schema"]
    P5["5.0 สร้างรายงานสรุป "]
    P6["6.0 แสดงแดชบอร์ด"]
    D1[("D1 ข้อมูลดิบ")]
    D2[("D2 คลังข้อมูลการรับชม")]
    D3[("D3 Star Schema การรับชม")]
    end
    
    %% Data Flows
    S -->|"ข้อมูลการใช้งานผู้ชม"|P1
    P1 -->|"โหลดข้อมูลดิบ"|D1
    D1 -->|"ข้อมูลดิบ"|P2
    P2 -->|"แจ้งเตือนคุณภาพข้อมูล"|AU
    P2 -->|"ข้อมูลสะอาด"|P3
    P3 -->|"ข้อมูลพร้อมใช้"|D2
    D2 -->|"ข้อมูลพร้อมใช้"|P4
    P4 -->|"Fact และ Dimension"|D3
    D3 -->|"Fact และ Dimension"|P5
    P5 -->|"รายงานสรุปผู้บริหาร"|A
    P5 -->|"รายงานสรุปการตลาด"|MKT
    D3 -->|"Fact และ Dimension"|P6
    B -->|"เงื่อนไขการกรอง"|P6
    MKT -->|"เงื่อนไขการกรอง"|P6
    P6 -->|"การเติบโตรายตลาด"|MKT
    AU -->|"เงื่อนไขการกรอง"|P6
    P6 -->|"ตัวชี้วัดตามกลุ่มผู้ชม"|AU
    P6 -->|"ความนิยมและช่องว่างเนื้อหา"|C
    P6 -->|"ผลการแนะนำคอนเทนต์"|P
```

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


