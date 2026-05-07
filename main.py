import streamlit as st
from google import genai
from PIL import Image

api_key = '你的Gemini API KEY'
client = genai.Client(api_key=api_key)

st.title('🖼️ 圖片文字擷取與翻譯')
st.set_page_config(layout='wide')

uploaded_file = st.file_uploader('上傳圖片 (JPG/PNG)', type=['jpg', 'png', 'jpeg'])


prompt = '請擷取這張圖片中的所有文字，並將其翻譯成繁體中文。用Markdown格式顯示翻譯後的結果。'

if uploaded_file is not None:
    image = Image.open(uploaded_file)

    with st.container(height=720):
        col1, col2 = st.columns(2)
        with col1:
            st.subheader('原始圖片')
            st.image(image, width='stretch')

        with col2:
            st.subheader('偵測結果')
            with st.spinner('Gemini 正在翻譯中...'):
                try:
                    response = client.models.generate_content(
                        model='gemini-2.5-flash', contents=[prompt, image]
                    )

                    st.markdown(body=response.text)
                except Exception as e:
                    st.error(f'發生錯誤：{e}')
