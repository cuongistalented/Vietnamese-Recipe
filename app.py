import os,tempfile
import streamlit as st
from PIL import Image
from detector.detect import IngredientDetector
from recommender.recipe_matcher import RecipeMatcher

MODEL_PATH="models/best.pt"
RECIPE_PATH="recipes/recipes.json"
CONFIDENCE=0.5
TOP_K=5

st.set_page_config(page_title="Hệ thống gợi ý món ăn",page_icon="🍳",layout="wide")

@st.cache_resource
def get_detector():
    return IngredientDetector(MODEL_PATH,CONFIDENCE)

@st.cache_resource
def get_matcher():
    return RecipeMatcher(RECIPE_PATH)

detector=get_detector()
matcher=get_matcher()

st.title("Gợi ý món ăn từ nguyên liệu")
st.caption("Tải ảnh lên để bắt đầu nhận diện nguyên liệu và gợi ý món ăn phù hợp.")

uploaded=st.file_uploader("Upload Image",type=["jpg","jpeg","png"])

if uploaded:
    with tempfile.NamedTemporaryFile(delete=False,suffix=os.path.splitext(uploaded.name)[1]) as tmp:
        tmp.write(uploaded.read())
        image_path=tmp.name

    result_image,detections=detector.detect(image_path)
    detected_names=[d["name"] for d in detections]
    recipes=matcher.recommend(detected_names,TOP_K)

    left,right=st.columns(2)

    with left:
        st.subheader("Ảnh được tải lên")
        st.image(Image.open(image_path),use_container_width=True)

    with right:
        st.subheader("Kết quả nhận diện")
        st.image(result_image,use_container_width=True)

    st.divider()

    st.subheader("Nguyên liệu được phát hiện")
    ing_cols=st.columns(4)
    for i,d in enumerate(detections):
        with ing_cols[i%4]:
            st.success(d["name"])

    st.divider()
    st.subheader("Món ăn được gợi ý")

    medals=["1","2","3"]
    for i,r in enumerate(recipes):
        medal=medals[i] if i<3 else "🍲"
        with st.container(border=True):
            st.markdown(f"### {medal} {r['name']}")
            c1,c2=st.columns(2)
            with c1:
                st.write(f"⏱️ **Thời gian nấu:** {r['cook_time']}")
            with c2:
                st.write(f"⭐ **Độ khó món ăn:** {r['difficulty']}")

            if r["matched"]:
                st.success("Nguyên liệu có sẵn: "+", ".join(r["matched"]))

            if r["missing"]:
                st.warning("Nguyên liệu còn thiếu: "+", ".join(r["missing"]))
            else:
                st.success("Tất cả nguyên liệu cần thiết đều có sẵn")
