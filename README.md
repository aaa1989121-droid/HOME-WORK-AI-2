# פרויקט מסד נתונים וקטורי - Pinecone & Semantic Search

מטרת הפרויקט היא להקים מסד נתונים וקטורי המאחסן מידע ארגוני ומאפשר חיפוש חכם (Semantic Search) מבוסס הקשר ומחלקות.

## דרישות מערכת
* Python 3.x
* Pinecone Client
* Sentence-Transformers (Model: `all-MiniLM-L6-v2`)

## שלבי הפרויקט

### 1. הגדרת ה-Index ב-Pinecone
יצרנו Index בשם `company-knowledge` עם המאפיינים הבאים:
- **Dimensions:** 384
- **Metric:** Cosine
- **Capacity mode:** Serverless (AWS)

### 2. הכנסת נתונים (Upsert)
השתמשנו ב-10 מסמכים בעברית המייצגים ידע של חברה (משאבי אנוש, IT, תפעול). 
כל מסמך עבר תהליך של **Embedding** והועלה יחד עם **Metadata** הכולל את שם המחלקה (`dept`).

### 3. חיפוש עם פילטור (Query & Metadata Filtering)
הקוד מאפשר לבצע שאילתה ולקבל את התוצאות הרלוונטיות ביותר רק ממחלקה ספציפית.
דוגמה לשאילתה שבוצעה: 
`"כמה ימי חופשה מגיעים לי?"` תחת הפילטר `dept: HR`.

## צילומי מסך מהמערכת (Screenshots)

### תוצאות החיפוש ב-Terminal
![Search Results](./results.png)

### נתונים ו-Metadata בתוך Pinecone
![Pinecone Data](./pinecone_data.png)

## הרצת הפרויקט
כדי להריץ את הקוד, יש להשתמש בפקודה:
```bash
python main.py
