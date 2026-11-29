
import streamlit as st
from datetime import datetime
import textwrap


# ==================================================
# 1. ХУУДАСНЫ ТОХИРГОО
# ==================================================

st.set_page_config(
    page_title="БЖИ тооцоолуур",
    page_icon="⚖️",
    layout="wide"
)


# ==================================================
# 2. ЗАГВАР (CSS)
# ==================================================

st.markdown("""
<style>

.stApp {
    background: #FFFFFF;
    color: #172554;
}

.block-container {
    max-width: 1450px;
    padding-top: 1rem;
    padding-bottom: 2rem;
}

h1, h2, h3, h4 {
    color: #17365D !important;
}

p, label, li {
    color: #334155;
}

/* Гарчиг */

.main-title {
    background: linear-gradient(110deg, #006D77, #17365D);
    color: white !important;
    font-size: 30px;
    font-weight: 800;
    padding: 27px 35px;
    border-radius: 12px 12px 0 0;
}

/* Оруулах хэсэг */

[data-testid="stForm"] {
    background: #FFFFFF;
    border: 1px solid #E2E8F0;
    border-radius: 0 0 12px 12px;
    padding: 25px;
    box-shadow: 0 3px 8px rgba(0,0,0,0.06);
}

/* Тоон талбар */

[data-testid="stNumberInput"] input {
    background-color: #FFFFFF !important;
    color: #17365D !important;
    border: 1px solid #CBD5E1 !important;
}

[data-testid="stNumberInput"] button {
    background-color: #F1F5F9 !important;
    color: #17365D !important;
}

/* Сонголтын товч */

[data-testid="stRadio"] label {
    color: #17365D !important;
}

/* Үндсэн товч */

div.stButton > button,
div.stFormSubmitButton > button {
    background-color: #006D77 !important;
    color: #FFFFFF !important;
    border: 1px solid #006D77 !important;
    border-radius: 9px;
    min-height: 45px;
    font-weight: 700;
}

div.stButton > button:hover,
div.stFormSubmitButton > button:hover {
    background-color: #075985 !important;
    color: #FFFFFF !important;
}

/* Үр дүнгийн гарчиг */

.result-heading {
    text-align: center;
    font-size: 29px;
    color: #17365D !important;
    margin-top: 15px;
    margin-bottom: 22px;
}

.result-value {
    font-size: 31px;
    color: #17365D !important;
    text-align: center;
    margin-bottom: 25px;
}

.result-value span {
    color: #075985 !important;
    font-weight: 700;
}

/* BMI өнгөт хэмжүүр */

.bmi-scale {
    display: flex;
    width: 100%;
    height: 20px;
    margin-top: 5px;
}

.scale-under {
    background: #AAB2B5;
    flex: 8.5;
}

.scale-healthy {
    background: #4D7C0F;
    flex: 6.5;
    border-left: 3px solid white;
}

.scale-over {
    background: #075985;
    flex: 5;
    border-left: 3px solid white;
}

.scale-obesity {
    background: #65336F;
    flex: 10;
    border-left: 3px solid white;
}

.scale-labels {
    display: flex;
    justify-content: space-between;
    color: #17365D !important;
    font-size: 13px;
    margin-top: 5px;
}

/* BMI заагч */

.marker-area {
    height: 45px;
    position: relative;
}

.bmi-marker {
    position: absolute;
    transform: translateX(-50%);
    text-align: center;
    top: 0;
}

.marker-triangle {
    color: #CE1742 !important;
    font-size: 22px;
    line-height: 24px;
}

.marker-category {
    color: #075985 !important;
    font-weight: 700;
    font-size: 14px;
    white-space: nowrap;
}

/* Ангиллын хүснэгт */

.category-table {
    width: 100%;
    border-collapse: collapse;
    margin-top: 22px;
    background: #FFFFFF;
}

.category-table th {
    padding: 15px 10px;
    text-align: left;
    color: #17365D !important;
    border-bottom: 1px solid #CBD5E1;
    font-size: 15px;
}

.category-table td {
    padding: 16px 10px;
    border-bottom: 1px solid #D1D5DB;
    color: #17365D !important;
    font-size: 15px;
}

.category-table tr.active {
    background-color: #E5F4F8;
}

.category-table small {
    color: #475569 !important;
    font-size: 12px;
}

.color-dot {
    display: inline-block;
    width: 15px;
    height: 15px;
    border-radius: 4px;
    margin-right: 9px;
    vertical-align: middle;
}

/* Зөвлөмжийн хэсэг */

.recommendation {
    background: #EAF5FA !important;
    border: 1px solid #BFDBE8;
    border-left: 5px solid #007C91;
    border-radius: 9px;
    padding: 20px;
    margin-top: 15px;
}

.recommendation h4 {
    color: #075985 !important;
    margin-top: 0;
}

.recommendation p {
    color: #17365D !important;
    margin-bottom: 0;
    line-height: 1.7;
}

/* Доод хэсэг */

.footer {
    text-align: center;
    color: #64748B !important;
    font-size: 13px;
    padding: 20px;
}

/* Түүхийн хүснэгт */

[data-testid="stDataFrame"] {
    border: 1px solid #E2E8F0;
    border-radius: 8px;
}

/* Анхааруулга */

[data-testid="stAlert"] {
    background-color: #EFF6FF;
    color: #17365D !important;
    border: 1px solid #BFDBFE;
}

[data-testid="stAlert"] p {
    color: #17365D !important;
}

</style>
""", unsafe_allow_html=True)


# ==================================================
# 3. SESSION STATE
# ==================================================

if "result" not in st.session_state:
    st.session_state.result = None

if "history" not in st.session_state:
    st.session_state.history = []


# ==================================================
# 4. BMI ТООЦООЛОХ ФУНКЦҮҮД
# ==================================================

def calculate_bmi(weight, height):

    height_m = height / 100

    bmi = weight / (height_m ** 2)

    return bmi


def get_category(bmi):

    if bmi < 18.5:
        return "Underweight", "Жин багатай"

    elif bmi < 25:
        return "Healthy", "Хэвийн жин"

    elif bmi < 30:
        return "Overweight", "Илүүдэл жин"

    else:
        return "Obesity", "Таргалалт"


def healthy_weight(height):

    height_m = height / 100

    minimum = 18.5 * (height_m ** 2)
    maximum = 24.9 * (height_m ** 2)

    return minimum, maximum


def get_weight_ranges(height):

    height_m = height / 100

    return {
        "Underweight": (
            None,
            18.5 * height_m ** 2
        ),

        "Healthy": (
            18.5 * height_m ** 2,
            25.0 * height_m ** 2
        ),

        "Overweight": (
            25.0 * height_m ** 2,
            30.0 * height_m ** 2
        ),

        "Obesity": (
            30.0 * height_m ** 2,
            None
        )
    }


# ==================================================
# 5. НҮҮР ХЭСГИЙН ГАРЧИГ
# ==================================================

st.markdown(
    '<div class="main-title">'
    'БИЕИЙН ЖИНГИЙН ИНДЕКС ТООЦООЛУУР'
    '</div>',
    unsafe_allow_html=True
)


# ==================================================
# 6. ХОЁР БАГАНАТАЙ ЗОХИОН БАЙГУУЛАЛТ
# ==================================================

left, right = st.columns(
    [1, 1],
    gap="large"
)


# ==================================================
# 7. ХЭРЭГЛЭГЧИЙН МЭДЭЭЛЭЛ ОРУУЛАХ
# ==================================================

with left:

    st.write("")

    with st.form("bmi_form"):

        unit = st.radio(
            "Хэмжих нэгжийн систем",
            ["АНУ-ын хэмжих систем", "Метрийн систем"],
            horizontal=True,
            index=1
        )

        st.write("")

        age = st.number_input(
            "Нас",
            min_value=2,
            max_value=120,
            value=18,
            step=1
        )

        if unit == "Метрийн систем":

            height = st.number_input(
                "Өндөр (сантиметр)",
                min_value=50.0,
                max_value=250.0,
                value=170.0,
                step=1.0
            )

            weight = st.number_input(
                "Жин (килограмм)",
                min_value=10.0,
                max_value=300.0,
                value=65.0,
                step=0.5
            )

        else:

            feet = st.number_input(
                "Өндөр (фут)",
                min_value=1,
                max_value=8,
                value=5
            )

            inches = st.number_input(
                "Нэмэлт инч",
                min_value=0,
                max_value=11,
                value=7
            )

            weight_lb = st.number_input(
                "Жин (фунт)",
                min_value=22.0,
                max_value=660.0,
                value=143.0
            )

        st.write("")

        calculate = st.form_submit_button(
            "БЖИ ТООЦООЛОХ",
            use_container_width=True
        )


# ==================================================
# 8. BMI ТООЦООЛОЛ
# ==================================================

if calculate:

    if unit == "Метрийн систем":

        height_cm = height
        weight_kg = weight

    else:

        total_inches = feet * 12 + inches

        height_cm = total_inches * 2.54

        weight_kg = weight_lb * 0.45359237

    bmi = calculate_bmi(
        weight_kg,
        height_cm
    )

    category_en, category_mn = get_category(bmi)

    result = {
        "BMI": round(bmi, 1),
        "Category": category_en,
        "Height": round(height_cm, 1),
        "Weight": round(weight_kg, 1),
        "Age": age,
        "Date": datetime.now().strftime(
            "%Y-%m-%d %H:%M"
        )
    }

    st.session_state.result = result

    st.session_state.history.insert(0, result)


# ==================================================
# 9. BMI ҮР ДҮНГ ХАРУУЛАХ
# ==================================================

with right:

    if st.session_state.result is not None:

        result = st.session_state.result

        bmi = result["BMI"]

        category_en, category_mn = get_category(bmi)

        st.markdown(
            '<div class="result-heading">'
            'Таны БЖИ-ийн үр дүн'
            '</div>',
            unsafe_allow_html=True
        )

        st.markdown(
            f'<div class="result-value">'
            f'Таны БЖИ: <span>{bmi}</span>'
            f'</div>',
            unsafe_allow_html=True
        )

        # BMI ЗААГЧИЙН БАЙРЛАЛ

        position = (bmi - 10) / 30 * 100

        position = max(0, min(100, position))

        # АНГИЛЛЫН ЗААГЧ

        marker_html = f"""
        <div class="marker-area">
            <div class="bmi-marker" style="left:{position}%;">
                <div class="marker-triangle">▼</div>
                <div class="marker-category">
                    {category_mn}
                </div>
            </div>
        </div>
        """

        st.markdown(
            textwrap.dedent(marker_html),
            unsafe_allow_html=True
        )

        # ӨНГӨТ BMI ХЭМЖҮҮР

        st.markdown("""
        <div class="bmi-scale">
            <div class="scale-under"></div>
            <div class="scale-healthy"></div>
            <div class="scale-over"></div>
            <div class="scale-obesity"></div>
        </div>

        <div class="scale-labels">
            <span>10</span>
            <span>18.5</span>
            <span>25.0</span>
            <span>30.0</span>
            <span>40+</span>
        </div>
        """, unsafe_allow_html=True)


        # АНГИЛЛЫН ХҮСНЭГТ

        ranges = get_weight_ranges(
            result["Height"]
        )

        def weight_range_text(category):

            lower, upper = ranges[category]

            if category == "Underweight":

                return "{:.1f} кг-аас бага".format(upper)

            elif category == "Healthy":

                return "{:.1f} - {:.1f} кг".format(
                    lower, upper
                )

            elif category == "Overweight":

                return "{:.1f} - {:.1f} кг".format(
                    lower, upper - 0.1
                )

            else:

                return "{:.1f} кг-аас их".format(
                    lower - 0.1
                )

        category_rows = [
            ("Underweight", "18.5-аас бага"),
            ("Healthy", "18.5 - 24.9"),
            ("Overweight", "25.0 - 29.9"),
            ("Obesity", "30.0 ба түүнээс дээш")
        ]

        table_data = []

        for name, bmi_range in category_rows:

            mongolian_category = {
                "Underweight": "Жин багатай",
                "Healthy": "Хэвийн жин",
                "Overweight": "Илүүдэл жин",
                "Obesity": "Таргалалт"
            }[name]

            table_data.append({
                "БЖИ-ийн ангилал": mongolian_category + " (" + bmi_range + ")",
                "Жингийн хэмжээ": weight_range_text(name)
            })

        st.table(table_data)


        # ЗӨВЛӨМЖ

        st.write("")

        st.subheader("💡 Танд өгөх зөвлөмж")

        if result["Age"] < 18:

            recommendation = (
                "Таны БЖИ-г тооцооллоо. Гэхдээ 18 нас хүрээгүй хүний "
                "хувьд насанд хүрэгчдийн БЖИ ангиллыг шууд ашиглах боломжгүй. "
                "Нас, хүйсэд тохирсон өсөлтийн хүснэгт шаардлагатай. "
                "Иймд мэргэжлийн эмч, эрүүл мэндийн ажилтнаас зөвлөгөө аваарай."
            )

        else:

            min_weight, max_weight = healthy_weight(
                result["Height"]
            )

            if bmi < 18.5:

                difference = (
                    min_weight - result["Weight"]
                )

                recommendation = (
                    "Таны БЖИ насанд хүрэгчдийн хэвийн жингийн хэмжээнээс бага байна. "
                    "Хэвийн жингийн доод хязгаарт хүрэх тооцоолсон зөрүү "
                    "ойролцоогоор "
                    f"{difference:.1f} кг байна. "
                    "Хооллолтын тохиромжтой төлөвлөгөөг эрүүл мэндийн мэргэжилтэнтэй зөвлөлдөөрэй."
                )

            elif bmi >= 25:

                difference = (
                    result["Weight"] - max_weight
                )

                recommendation = (
                    "Таны одоогийн жин болон насанд хүрэгчдийн хэвийн БЖИ-ийн "
                    "дээд хязгаарын хоорондох тооцоолсон зөрүү "
                    "ойролцоогоор "
                    f"{difference:.1f} кг байна. "
                    "Энэ нь заавал хасах ёстой жингийн хэмжээ биш юм. "
                    "Эрүүл дадлыг аажмаар хэвшүүлж, "
                    "тогтвортой өөрчлөлт хийх нь зүйтэй."
                )

            else:

                recommendation = (
                    "Таны БЖИ насанд хүрэгчдийн хэвийн жингийн ангилалд байна. "
                    "Тэнцвэртэй хооллож, тогтмол хөдөлгөөн хийж, "
                    "хангалттай унтаж амрах нь "
                    "эрүүл мэндээ дэмжихэд тустай."
                )

        recommendation_html = f"""
        <div class="recommendation">
            <h4>Хувийн зөвлөмж</h4>
            <p>{recommendation}</p>
        </div>
        """

        st.markdown(
            textwrap.dedent(recommendation_html),
            unsafe_allow_html=True
        )

        st.caption(
            "Тооцоолсон огноо: " + result["Date"]
        )

    else:

        st.markdown(
            '<div class="result-heading">'
            'Таны БЖИ-ийн үр дүн'
            '</div>',
            unsafe_allow_html=True
        )

        st.info(
            "Өндөр, жингээ оруулаад БЖИ тооцоолох товчийг дарна уу."
        )


# ==================================================
# 10. ТООЦООЛЛЫН ТҮҮХ
# ==================================================

st.divider()

st.subheader("🕘 Тооцооллын түүх")

if st.session_state.history:

    history_data = []

    for item in st.session_state.history:

        history_data.append({
            "Огноо": item["Date"],
            "Нас": item["Age"],
            "Өндөр (см)": item["Height"],
            "Жин (кг)": item["Weight"],
            "БЖИ": item["BMI"],
            "Ангилал": get_category(item["BMI"])[1]
        })

    st.dataframe(
        history_data,
        use_container_width=True,
        hide_index=True
    )

    if st.button("🗑️ Тооцооллын түүхийг цэвэрлэх"):

        st.session_state.history = []

        st.session_state.result = None

        st.rerun()

else:

    st.caption(
        "Таны тооцооллын түүх энд харагдана."
    )


# ==================================================
# 11. ХӨЛ ХЭСЭГ
# ==================================================

st.divider()

st.markdown(
    '<div class="footer">'
    'Биеийн жингийн индекс тооцоолуур | Алгоритм ба програмчлалын бие даалт'
    '</div>',
    unsafe_allow_html=True
)
