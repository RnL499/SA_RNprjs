# AI Agent Development Log (開發變更紀錄)

此檔案紀錄了 AI Agent 在本次開發任務中對專案代碼進行的所有修改、新增與調整。

---

## 📅 2026-06-09

### 9. 將共用母版改為 UIUX 文件的實際介面語言
*   **修改** [templates/base.html](file:///d:/SAprjs/templates/base.html)：
    *   將原本偏通用 Bootstrap 的母版改成更接近 `UIUX/` 檔案的實際結構，加入深色側邊欄、側欄導覽、系統標題與卡片式主內容區。
    *   讓左側導覽、內容卡片、標題線條與頁面層次更貼近 `UIUX/login.html`、`UIUX/admin.html`、`UIUX/SC.html`、`UIUX/TCC.html` 等範本的設計語言。
    *   保留 `block content`、`page_title`、`page_description`，方便後續頁面依同一套 UIUX interface 擴充。

### 10. 變更說明補充
*   這次調整不是只「看起來像」，而是把 `UIUX/` 內多個 HTML 檔的共同視覺元素抽成共用母版。
*   目前系統主介面可視為已採用 UIUX 版型作為設計基準。

### 7. 調整全站母版以使用 UIUX interface
*   **修改** [templates/base.html](file:///d:/SAprjs/templates/base.html)：
    *   強化母版的視覺語言，使其更貼近 `UIUX/` 既有頁面的介面風格，包含深灰藍系導覽、柔和卡片陰影、霧面白底與綠色品牌強調色。
    *   新增上方資訊條與內容標題區，讓共用版型更符合 UIUX 頁面常見的系統感與層次結構。
    *   補上 `page_title` 與 `page_description` 區塊，讓後續頁面可依 UIUX 介面規範自訂頁首文案。

### 8. 變更說明補充
*   本次調整的重點是「使用 UIUX 裡的 interface」作為全站母版依據，而非另外建立一套全新風格。
*   既有的 Bootstrap 5 CDN 與 Django `block content` 結構仍維持不變，只是把版面語氣調整得更接近 `UIUX/` 集合。

### 5. 建立全站共用母版（Base Layout）
*   **新增** [templates/base.html](file:///d:/SAprjs/templates/base.html)：
    *   建立完整 HTML5 架構，並以 Bootstrap 5 CDN 直接引入 CSS 與 JS，符合專案要求。
    *   依照 UIUX 範本的視覺語言延伸共用母版，包含深色導覽列、穩定的品牌色與柔和背景層次。
    *   建立響應式 Navbar，放入「選課成績系統」Logo，以及「登入」、「課程清單」、「我的選課」、「成績查詢」導覽項目。
    *   在內容區使用 `<div class="container">` 包住 `{% block content %}{% endblock %}`，提供後續頁面繼承與擴充。
*   **修改** [studentsys/settings.py](file:///d:/SAprjs/studentsys/settings.py)：
    *   將 Django 模板搜尋路徑加入 `BASE_DIR / 'templates'`，確保新建的全站共用母版可被正確載入。

### 6. 變更說明補充
*   本次未刪除既有 UIUX 範本檔案，但在母版樣式中主動沿用其既有的深灰藍、翠綠與霧面卡片風格，讓新頁面和現有 `UIUX/` 視覺一致。
*   `base.html` 額外保留 `extra_head` 與 `extra_scripts` 區塊，方便後續頁面只在需要時注入客製樣式或腳本。

### 1. 新增專案結構與設定
*   **新增** [__init__.py](file:///d:/SAprjs/__init__.py) 至專案根目錄，使 Django 與 Python 能將根資料夾 `SAprjs` 視為一個可匯入的 App 模組。
*   **修改** [studentsys/settings.py](file:///d:/SAprjs/studentsys/settings.py)：
    *   在最上方插入 `sys.path.insert(0, str(BASE_DIR.parent))`，允許 Django 解析根目錄 `SAprjs` 作為 App。
    *   在 `INSTALLED_APPS` 列表中註冊 `'SAprjs'`，使 Django 能夠載入並遷移此 App 的資料庫模型。
    *   將 `ALLOWED_HOSTS` 修改為 `['*']`，以方便本地與外部開發測試。

---

### 2. 建立與優化資料庫模型 (Models)
*   **新增** [models.py](file:///d:/SAprjs/models.py)（依據資料庫 ERD 設計圖建立）：
    *   **ROLES 表 (Role)**：新增 `role_id` (PK), `role_name`, `description`。
    *   **DEPARTMENTS 表 (Department)**：新增 `dept_id` (PK), `dept_name`, `office`。
    *   **USERS 表 (User)**：新增 `user_id` (PK), 關聯 `role` (FK), `user_name`, `user_num`, 關聯 `dept` (FK), `user_phone`, `status`, `address`, `password`, `email`, `is_active`, `created_at`, `update_at`, `start_date`, `office`, `grade_year`, `class_name` 等。
    *   **SEMESTERS 表 (Semester)**：新增 `semester_id` (PK), `year`, `term`, `start_date`, `end_date`, `is_current`。
    *   **COURSE_CATALOG 表 (CourseCatalog)**：新增 `course_id` (PK), `course_name`, `credit`, 關聯 `dept` (FK), `description`。
    *   **COURSE_OFFERINGS 表 (CourseOffering)**：新增 `offering_id` (PK), 關聯 `user` (FK - 老師), 關聯 `course` (FK), 關聯 `semester` (FK), `max_students`, `classroom`, `schedule_time`, `status`。
    *   **ENROLLMENTS 表 (Enrollment)**：新增 `enrollment_id` (PK), 關聯 `user` (FK - 學生), 關聯 `offering` (FK), `enroll_date`, `status`。
    *   **GRADES 表 (Grade)**：一對一關聯 `enrollment` (OneToOneField), `midterm_score`, `final_score`, `usual_score`, `total_score`, `grade_letter`, `GPA`, `graded_at`。
    *   所有模型均正確配置了 `ForeignKey` 與 `on_delete=models.CASCADE` 或 `on_delete=models.SET_NULL` 關聯約束。
*   **刪除**：原先暫時寫入 `models.py` 中的 runtime 檔案寫入 Signal 邏輯（因確認 AI Agent Log 指的是本開發異動日誌，而非系統運行時的 Audit Log）。

---

### 3. 新增後台管理註冊
*   **新增** [admin.py](file:///d:/SAprjs/admin.py)：
    *   將上述所有模型 (`Role`, `Department`, `User`, `Semester`, `CourseCatalog`, `CourseOffering`, `Enrollment`, `Grade`) 全部註冊到 Django 管理後台 (`admin.site.register`)。
    *   在各管理類別中設定 `list_display`（列表欄位顯示）、`search_fields`（搜尋欄位）與 `list_filter`（過濾器），提升後台操作便利性。

---

### 4. 資料庫遷移與測試
*   **執行** `python manage.py makemigrations SAprjs`：產生 `0001_initial.py` 與 `0002_delete_aiagentlog.py` 遷移檔。
*   **執行** `python manage.py migrate`：將上述模型結構正式套用至本地的 SQLite 資料庫（`db.sqlite3`），成功建立所有資料表。
*   **執行** `python manage.py check`：驗證無任何系統配置與 Django 模型衝突問題。
