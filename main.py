# import streamlit as st
# import langchain_helper

# st.title("Restaurant Name Generator")

# cuisine = st.sidebar.selectbox("Pick a Cuisine", ("Indian", "Italian", "Mexican", "Arabic", "American"))

# btn = st.sidebar.button("Find")

# if btn and cuisine:
#     response = langchain_helper.generate_restaurant_name_and_items(cuisine)
#     st.header(response['restaurant_name'].strip())
#     menu_items = response['menu_items'].strip().split(",")
#     st.write("**Menu Items**")
#     for item in menu_items:
#         st.write("-", item)

import streamlit as st
import langchain_helper

st.set_page_config(
    page_title="Restaurant Name Generator",
    page_icon="🍽️",
    layout="centered"
)

# ---------- CUSTOM CSS ----------
st.markdown("""
<style>
    .title {
        text-align: center;
        font-size: 40px !important;
        color: #FF4B4B;
        font-weight: 900;
    }

    .subtext {
        text-align: center;
        font-size: 18px;
        color: #555;
    }

    .result-card {
        background: #ffffff;
        padding: 25px;
        border-radius: 12px;
        box-shadow: 0px 4px 15px rgba(0,0,0,0.1);
        margin-top: 20px;
    }

    .restaurant-name {
        font-size: 28px;
        color: #1e88e5;
        font-weight: 800;
        text-align: center;
    }

    .menu-title {
        font-size: 20px;
        font-weight: 700;
        margin-top: 10px;
        color: #444;
    }

    .menu-item {
        font-size: 17px;
        padding-left: 10px;
    }
</style>
""", unsafe_allow_html=True)


# ---------- HEADER ----------
st.markdown("<p class='title'>🍽️ Restaurant Name Generator</p>", unsafe_allow_html=True)
st.markdown("<p class='subtext'>Generate a fancy restaurant name and menu ideas instantly!</p>", unsafe_allow_html=True)

st.write("")

# ---------- SIDEBAR ----------
st.sidebar.header("🔧 Configuration")
cuisine = st.sidebar.selectbox(
    "Pick a Cuisine",
    ("Indian", "Italian", "Mexican", "Arabic", "American")
)

generate_btn = st.sidebar.button("✨ Generate Restaurant")

# ---------- MAIN ----------
if generate_btn and cuisine:
    with st.spinner("Cooking ideas... 🔥"):
        response = langchain_helper.generate_restaurant_name_and_items(cuisine)

    restaurant_name = response['restaurant_name'].strip()
    menu_items = [item.strip() for item in response['menu_items'].split(",")]

    # st.markdown("<div class='result-card'>", unsafe_allow_html=True)
    st.markdown(f"<p class='restaurant-name'>{restaurant_name}</p>", unsafe_allow_html=True)

    st.markdown("<p class='menu-title'>🍴 Menu Suggestions</p>", unsafe_allow_html=True)

    for item in menu_items:
        st.markdown(f"<p class='menu-item'>✔️ {item}</p>", unsafe_allow_html=True)

    st.markdown("</div>", unsafe_allow_html=True)

else:
    st.info("Select a cuisine and click **Generate Restaurant** to begin 😊")
