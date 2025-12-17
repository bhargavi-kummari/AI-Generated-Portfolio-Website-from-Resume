import streamlit as st
import dotenv
from dotenv import load_dotenv
import langchain
from langchain_google_genai import ChatGoogleGenerativeAI
import os
import PyPDF2
import zipfile

load_dotenv()


os.environ["GOOGLE_API_KEY"]=os.getenv("gak")
st.title("AI-Generated Portfolio Website from Resume")
if "prompt" not in st.session_state:
    st.session_state.prompt = ""
uploaded_files = st.file_uploader("Upload your resume", type="pdf")

def pdf_to_text(uploaded_file):
    reader = PyPDF2.PdfReader(uploaded_file)
    text = ""
    for page in reader.pages:
        txt = page.extract_text()
        if txt:
            text += txt + "\n"
    return text
if uploaded_files:
    if st.button("generate prompt"):
        text = pdf_to_text(uploaded_files)
        model=ChatGoogleGenerativeAI(model="gemini-2.5-flash-lite")
        message=[("system","""You are a prompt-engineering assistant. Read the user's resume and generate a detailed prompt that another LLM can use to create a personal portfolio website. Include:
        Full name
        Skills
        Projects
        Education
        Experience
        Achievements
        Color/theme/style preferences (guess logically)
                  
        Structure and sections needed in the website.""")]
        message.append(("user",text))
        result=model.invoke(message)
        st.session_state.prompt=result.content
        st.text_area("Prompt",st.session_state.prompt)
if st.button("generate app"):
    model1 = ChatGoogleGenerativeAI(model="gemini-2.5-flash-lite")

    message1 = [
        ("system", """
You are having 10 plus years experience in web development mainly frontend. generate html,css, javascript code
         for a full frontend website based on the user prompt 

return output exactly in the below format 
         
--1st--
[html code]
--1st--
         

--2nd--
[css code]
--2nd--
         

--3rd--
[javascript code]
--3rd--
"""),("user",st.session_state.prompt)]

    result1 = model1.invoke(message1).content

    html_block = result1.split("--1st--")[1]
    html = html_block.strip().removeprefix("```html\n").removesuffix("\n```")

    css_block = result1.split("--2nd--")[1]
    css = css_block.strip().removeprefix("```css\n").removesuffix("\n```")

    js_block = result1.split("--3rd--")[1]
    js = js_block.strip().removeprefix("```javascript\n").removesuffix("\n```")

    

    with open("ht.html", "w") as file:
        file.write(html)
        

    with open("style.css", "w") as file:
        file.write(css)

    with open("script.js", "w") as file:
        file.write(js)

    with zipfile.ZipFile("website.zip","w") as f:
        f.write("ht.html")
        f.write("style.css")
        f.write("script.js")
    st.download_button("click to download the file",data=open("website.zip","rb"),file_name="website.zip")
    st.write("success")