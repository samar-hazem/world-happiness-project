
import pandas as pd

# دالة لتوحيد أسماء الأعمدة عبر السنوات المختلفة
def standardize_columns(df):
    # توحيد أسماء الأعمدة التي قد تختلف بين السنوات
    df = df.rename(columns={
        'Country': 'Country',
        'Country Name': 'Country',
        'Happiness Rank': 'Happiness Rank',
        'Happiness Score': 'Happiness Score',
        'Score': 'Happiness Score',
        'Happiness.Score': 'Happiness Score', 
        'Life Ladder': 'Happiness Score',
        'Economy (GDP per Capita)': 'GDP per Capita',
        'GDP per capita': 'GDP per Capita',
    })
    return df

# مسارات الملفات لكل سنة
files = {
    2015: "بيانات المشروع/2015.csv",
    2016: "بيانات المشروع/2016.csv",
    2017: "بيانات المشروع/2017.csv",
    2018: "بيانات المشروع/2018.csv",
    2019: "بيانات المشروع/2019.csv"
}

# تحميل البيانات وتوحيدها في قائمة
dataframes = []
for year, path in files.items():
    df = pd.read_csv(path)
    df = standardize_columns(df)
    df['Year'] = year
    dataframes.append(df)

# واحد  DataFrame  دمج جميع البيانات في
merged_df = pd.concat(dataframes, ignore_index=True)
df = merged_df.copy()                                  # نسخة للعمل عليها

# عرض أول 5 صفوف للتأكد من الدمج
print("First 5 rows of the merged dataset:")               
print(merged_df.head())
#------------------------------------------------------
#  هل الدخل المرتفع يعني سعادة مرتفعة؟

import matplotlib.pyplot as plt
import seaborn as sns
plt.figure(figsize=(8, 6))
sns.scatterplot(data=merged_df, x="GDP per Capita", y="Happiness Score", hue="Region")
plt.title("Does High Income Always Mean High Happiness?")
plt.xlabel("GDP per Capita")
plt.ylabel("Happiness Score")
plt.grid(True)
plt.tight_layout()
plt.show()
#-----------------------------------------------------
# 1. عرض الإحصاءات الوصفية للبيانات الرقمية
print("\n Descriptive statistics of the dataset:")
print(merged_df.describe())

# 2. عرض معلومات عن أنواع البيانات وعدد القيم غير الفارغة لكل عمود
print("\n Dataset information and data types:")
print(merged_df.info())

# 3. فحص القيم المفقودة في كل عمود وعددها
print("\n Number of missing values in each column:")
print(merged_df.isnull().sum())

# 4. فحص وجود صفوف مكررة وعددها
print("\n Number of duplicated rows in the dataset:")
print(merged_df.duplicated().sum())

print("----------------------------------------------------------------------------------------------------")

#--------------------تنظيف البيانات والمعالجة المبدئية --------------------

# 1- التعامل مع القيم المفقودة           

import matplotlib.pyplot as plt   
import seaborn as sns 
#                                                               #  A- قمنا بتحديد القيم الفارغة او المفقودة 
# رسم خريطة توضح أماكن القيم المفقودة في البيانات
plt.figure(figsize=(9, 6))                                      # حجم الشكل
sns.heatmap(df.isnull(), cmap='Reds', yticklabels=False)
plt.title("Missing Values Heatmap")                             # عنوان الرسم
plt.tight_layout()
plt.show()
# سيتم عرض رسم بياني باللون الاحمر يحتوي على اماكن الخلايا الفارغة

print(df.isnull())                                              # للقيم المفقودة  True تعطي جدول يحتوي على  df.isnull() 

# من الممكن حذف العناصر المفقوده لو كانت قليله لكني اخترت اني اعوض بالقيمه المتوسطة
#                                                              B- التعويض بالقيمة المتوسطة أو الوسيط 

missing_cols = df.columns[df.isnull().any()]                   # تحديد الأعمدة التي تحتوي على قيم مفقودة

# تعويض القيم المفقودة
for col in missing_cols:                                       # بنمر على كل عمود فيه بيانات ناقصة
    if df[col].dtype in ['float64', 'int64']:                  # إذا نوع العمود رقمي (يعني أرقام حقيقية أو صحيحة):
        df[col] = df[col].fillna(df[col].mean())               # بنعوض القيم المفقودة باستخدام المتوسط
    else:
        df[col] = df[col].fillna(df[col].mode()[0])            # إذا العمود ليس رقمي، بنعوض باستخدام النمط (أكثر قيمة مكررة)

print(df.head())
print(" Missing values have been imputed using mean or mode.") # تم التعويض بالقيمه المتوسطة

# صار عنا نسخة من البيانات بدون أي قيم مفقودة، وجاهزة للتحليل أو للرسم أو النمذجة.
#-----------------------------------------------------------------------------------------------------------------------

# 2- معالجة القيم الشاذة 

import seaborn as sns
import matplotlib.pyplot as plt

target_columns = [ 'GDP per Capita', 'Family', 'Freedom']            # قائمة الأعمدة اللي بدنا نطبق عليها المعالجة

df_outlier_fixed = df.copy()                                         # أنشأنا نسخة من البيانات حتى نحافظ على الأصلية، ونعمل المعالجة بأمان في نسخة منفصلة 

for col in target_columns:
    plt.figure(figsize=(12, 4))                                      # S- Winsorization قبل  Boxplot عرض
    plt.subplot(1, 2, 1)
    sns.boxplot(x=df_outlier_fixed[col], color='salmon')
    plt.title(f"{col} - Before Winsorization")

    non_null = df_outlier_fixed[col].dropna()                         # A- بدقة IQR حذف القيم الفارغة مؤقتا لحساب
#                                                                     # B- وحدود القيم الطبيعية IQR حساب 
    Q1 = non_null.quantile(0.25)  # الربع الأول                 
    Q3 = non_null.quantile(0.75)  # الربع الثالث
    IQR = Q3 - Q1                 # النطاق بين الربعين
    lower = Q1 - 1.5 * IQR        # الحد الأدنى الطبيعي
    upper = Q3 + 1.5 * IQR        # الحد الأعلى الطبيعي
#                                                                     #  C- Winsorization استبدال القيم الشاذة بالحدود المحسوبة       

    df_outlier_fixed.loc[df_outlier_fixed[col] < lower, col] = lower  # القيم الأصغر من الحد الأدنى تم استبدالها بالحد الأدنى.
    df_outlier_fixed.loc[df_outlier_fixed[col] > upper, col] = upper  # القيم الأكبر من الحد الأعلى تم استبدالها بالحد الأعلى.

#                                                                     # D- Winsorization تعويض القيم الفارغة بمتوسط العمود بعد تطبيق
    df_outlier_fixed[col] = df_outlier_fixed[col].fillna(df_outlier_fixed[col].mean()) 

    plt.subplot(1, 2, 2)                                              # E-  بعد المعالجة لعرض التوزيع الجديد والتأكد من اختفاء القيم الشاذة Boxplot  رسم
    sns.boxplot(x=df_outlier_fixed[col], color="skyblue")
    plt.title(f"{col} - After Winsorization")
    plt.tight_layout()
    plt.show()

#-----------------------------------------------------------------------------------------
# 3- فحص انواع البيانات  ومن الواضح للايوجد داعي للتحويل
print("Data types")
print(merged_df.dtypes)
#-----------------------------------------------------------------------------------------

# 4- (Scaling) تطبيع , ترميز او مقياس الميزات

# " سنقوم وفقا للبيانات باستخدام التطبيع  "يوحد نطاق الأعمدة الرقمية إلى المدى من 0 إلى 1   
#                                                                            # A-  Normalization التطبيع
from sklearn.preprocessing import MinMaxScaler                               # sklearn من مكتبة MinMaxScaler استدعاء 
# الأعمدة الرقمية اللي بدنا نطبّعها
numeric_cols = ['GDP per Capita', 'Family', 'Freedom', 'Happiness Score', 'Social support', 'Healthy life expectancy']

df_normalized = df_outlier_fixed.copy()                                     # إنشاء نسخة من البيانات الأصلية بعد معالجة القيم المفقودة والقيم الشاذة
scaler = MinMaxScaler()                                                     # إنشاء أداة التطبيع

df_normalized[numeric_cols] = scaler.fit_transform(df_normalized[numeric_cols]) # على الاعمدة المحدده MinMaxScaler تطبيق

print(df_normalized[numeric_cols].head())                                   # عرض أول 5 صفوف بعد التطبيع
print(" Feature Scaling completed using MinMaxScaler.")                     #  رسالة بتوضح إنه خلصنا التطبيع

#------------------------------------------------------
# 5- عرض أثر خطوات التنظيف
#                                                                            # A- إظهار ملخص قبل وبعد التنظيف
import matplotlib.pyplot as plt
import seaborn as sns

# الأعمدة الرقمية اللي تم تنظيفها وتطبيعها
target_columns = ['Family', 'Freedom', 'Social support', 'Healthy life expectancy']

# رسم مخططات التوزيع لكل عمود قبل وبعد التنظيف والتطبيع
for col in target_columns:
    plt.figure(figsize=(10, 4))

    sns.kdeplot(df[col].dropna(), fill=True, color='salmon', label='Before Cleaning')                     # قبل أي معالجة
    sns.kdeplot(df_outlier_fixed[col], fill=True, color='skyblue', label='After Winsorization')           # بعد حذف القيم الشاذة
    sns.kdeplot(df_normalized[col], fill=True, color='lightgreen', label='After Normalization')           # بعد التطبيع

    plt.title(f"Distribution of {col} Before and After Cleaning + Normalization", fontsize=14)
    plt.xlabel(col)
    plt.ylabel("Density")
    plt.legend()
    plt.tight_layout()
    plt.show()

    print(f" Before Cleaning: The original data may contain outliers and missing values.\n")                  # البيانات الأصلية قد تحتوي على قيم شاذة ومفقودة
    print(f" After Winsorization: Outliers were reduced by capping values using the IQR method.\n")           # IQR تم تقليل تأثير القيم الشاذة بقصها على حدود
    print(f" After Normalization: Values were scaled to a 0,1 range to ensure uniformity across features.\n") # تم تحويل القيم لتقع جميعها بين 0 و 1 لتوحيد النطاق
    print("─" * 80)

# ------------------------------------------- (EDA) التحليل الاستكشافي للبيانات--------------------------------------



import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd

# نسخة من البيانات التي تم تنظيفها وتطبيعها
df = df_normalized.copy()

# ========================= 1. التوزيعات (Distributions) ==============
# هدفها: فهم توزيع القيم لكل سنة (مثل: هل هي متمركزة، منتشرة، فيها ذيل...)

numeric_cols = ['GDP per Capita', 'Family', 'Freedom', 'Happiness Score']
for col in numeric_cols:
    plt.figure(figsize=(10, 4))

    # KDE  Plot
    sns.kdeplot(df[col], fill=True, color='skyblue')
    plt.title(f"Distribution (KDE) of {col}")
    plt.xlabel(col)
    plt.ylabel("Density")
    plt.tight_layout()
    plt.show()

    # Histogram + KDE
    plt.figure(figsize=(10, 4))
    sns.histplot(df[col], bins=30, kde=True, color='salmon')
    plt.title(f"Histogram and KDE of {col}")
    plt.xlabel(col)
    plt.ylabel("Count")
    plt.tight_layout()
    plt.show()

# ========================= 2. العلاقات (Relationships) ================
# ( مرتبط بالسعادة؟ GDP هل مثل) هدفها: فحص العلاقة بين السمات الرقمية 

# الأعمدة التي سنستخدمها لدراسة العلاقات بينها
relation_cols = ['GDP per Capita',  'Social support', 'Happiness Score']
#  رسم مخططات التشتت بين كل سمة ودرجة السعادة 
for col in relation_cols:
    if col != 'Happiness Score':  # ضد نفسها Score نتجنب رسم
        plt.figure(figsize=(6, 4))
        sns.scatterplot(data=df, x=col, y='Happiness Score', color='mediumseagreen')
        plt.title(f"Relationship between {col} and Happiness Score", fontsize=12)
        plt.xlabel(col)
        plt.ylabel('Happiness Score')
        plt.tight_layout()
        plt.show()

# لعرض العلاقات بين جميع الاعمدة مع التوزيعات  Pair Plot رسم مخططات الازواج
sns.pairplot(df[relation_cols], kind='scatter', diag_kind='kde', palette='Set2')
plt.suptitle("Pairwise Relationships Between Key Features", y=1.0, fontsize=10)
plt.show()

# ========================= 3. الاتجاهات (Trends) ======================
# هدفها: تتبع كيف تغيرت القيم عبر الزمن (مثلاً متوسط السعادة لكل سنة)

trend_df = df.copy()
trend_df = trend_df.groupby("Year")[['Happiness Score', "GDP per Capita", "Freedom"]].mean().reset_index()

plt.figure(figsize=(10, 6))
for col in ['Happiness Score', 'GDP per Capita', 'Freedom']:
    plt.plot(trend_df['Year'], trend_df[col], marker='o', label=col)

plt.title("Average Values over Years (Trend Analysis)")
plt.xlabel("Year")
plt.ylabel("Average Value")
plt.legend()
plt.grid(True)
plt.tight_layout()
plt.show()

# ========================= 4. المقارنات (Comparisons) ===============
# هدفها: مقارنة متغيرات محددة بين دول أو مناطق أو مجموعات

#لمقارنة السعادة بين السنوات Boxplot مثال باستخدام
plt.figure(figsize=(10, 6))
sns.boxplot(x='Year', y='Happiness Score', data=merged_df, color='skyblue')
plt.title("Happiness Score Comparison across Years")
plt.xlabel("Year")
plt.ylabel("Happiness Score")
plt.tight_layout()
plt.show()

# بعد التطبيع  GDP لمقارنة اعلى الدول في Barplot مثال باستخدام
top_countries = df.groupby("Country")["GDP per Capita"].mean().sort_values(ascending=False).head(10)

plt.figure(figsize=(12, 6))
sns.barplot(x=top_countries.values, y=top_countries.index, color='steelblue')
plt.title("Top 10 Countries by GDP per Capita (Normalized)")
plt.xlabel("Normalized GDP per Capita")
plt.ylabel("Country")
plt.tight_layout()
plt.show()

#------------------------------------------------------------ هندسة الميزات -----------------------------------------------  Bonus

#                                                                           Wellbeing Score : ميزة 
import matplotlib.pyplot as plt
import seaborn as sns

# 1- إنشاء الميزة الجديدة Wellbeing Score
# نأخذ المتوسط بين 4 أعمدة رئيسية تمثل الرفاهية
df_normalized["Wellbeing Score"] = df_normalized[[
    "GDP per Capita",
    "Healthy life expectancy",
    "Social support",
    "Freedom"
]].mean(axis=1)

print("✅ Feature 'Wellbeing Score' has been successfully created.\n")

# =============================
# 2- Line Plot: عبر السنوات Wellbeing Score تطور متوسط
# =============================
trend_df = df_normalized.groupby("Year")["Wellbeing Score"].mean().reset_index()

plt.figure(figsize=(10, 6))
sns.lineplot(data=trend_df, x="Year", y="Wellbeing Score", marker="o", color="mediumvioletred")
plt.title("Average Wellbeing Score Over the Years", fontsize=14)
plt.xlabel("Year")
plt.ylabel("Average Wellbeing Score")
plt.grid(True)
plt.tight_layout()
plt.show()

# =============================
# 3- Bar Plot: Wellbeing Score اعلى عشر دول حسب
# =============================
top_wellbeing = df_normalized.groupby("Country")["Wellbeing Score"].mean().sort_values(ascending=False).head(10)

plt.figure(figsize=(12, 6))
sns.barplot(x=top_wellbeing.values, y=top_wellbeing.index, color='seagreen')
plt.title("Top 10 Countries by Wellbeing Score", fontsize=14)
plt.xlabel("Average Wellbeing Score")
plt.ylabel("Country")
plt.tight_layout()
plt.show()


#------------------------------------- النمذجة الاحصائية --------------------------------------------

#                                                                     # Linear Regression نموذج الانحدار الخطي
#                                                                          # Wellbeing Score المؤثر
#                                                                          # Happiness Score المتاثر
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import r2_score

# المتغير المستقل والتابع
X = df_normalized[['Wellbeing Score']]
y = df_normalized['Happiness Score']

# تقسيم البيانات إلى تدريب واختبار (80% تدريب، 20% اختبار)
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# إنشاء نموذج الانحدار الخطي
model = LinearRegression()
# تدريب النموذج على بيانات التدريب
model.fit(X_train, y_train)

# التنبؤ على بيانات الاختبار
y_pred = model.predict(X_test)

# تقييم النموذج باستخدام معامل التحديد R²
r2 = r2_score(y_test, y_pred)

# نتائج النموذج
print("Model Evaluation Results:")                                                  # نتائج تقييم النموذج
print(f"- R-squared (R² Score): {r2:.4f}")                                          # معامل التحديد (R² Score)
print("\nModel Coefficients:")                                                      # معاملات النموذج
print(f"- Slope (Coefficient): {model.coef_[0]:.4f}")                               # الميل (Coefficient)
print(f"- Y-intercept (Intercept): {model.intercept_:.4f}")                         # القطع مع المحور (Intercept)

plt.figure(figsize=(10, 6))                                                          # تحديد حجم الرسم
plt.scatter(X_test, y_test, color='blue', label="Action data")                       # نقاط البيانات الحقيقية
plt.plot(X_test, y_pred, color='red', linewidth=2, label="prediction line")           # خط الانحدار
plt.xlabel('luxury level Wellbeing Score')                                            # تسمية المحور السيني
plt.ylabel('degree of happiness Happiness Score')                                     # تسمية المحور الصادي
plt.title("The relationship between well-being and happiness")                        # عنوان الرسم
plt.legend()                                                                          # إظهار وسيلة الإيضاح
plt.grid(True)                                                                        # إظهار الشبكة
plt.show()                                                                            # عرض الرسم

# تفسير النتائج
print("\nModel Interpretation:")  # تفسير النموذج
# Happiness Score  تؤدي الى زيادة بمقدار الميل نقطة في Wellbeing Score كل زيادة بمقدار نقطة في
print(f"For every 1-point increase in Wellbeing Score, Happiness Score increases by {model.coef_[0]:.4f} points")  

# إذا كانت درجة الرفاهية صفر، فهذه هي القيمة المتوقعة للسعادة حسب النموذج 
print(f"When Wellbeing Score is zero, the predicted Happiness Score is {model.intercept_:.4f}")