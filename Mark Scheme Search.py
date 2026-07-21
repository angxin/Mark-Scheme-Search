import requests
from bs4 import BeautifulSoup
from pathlib import Path
import pdfplumber
import io
import json
import streamlit as st
import base64
import urllib

subjects = {"Economics (0455)":"https://papers.xtremepape.rs/index.php?dirpath=./CAIE/IGCSE/Economics+%280455%29/&order=0",
        "History (0470)":"https://papers.xtremepape.rs/index.php?dirpath=./CAIE/IGCSE/History+%280470%29/&order=0",
        "Additional Mathematics (0606)":"https://papers.xtremepape.rs/index.php?dirpath=./CAIE/IGCSE/Mathematics+-+Additional+%280606%29/&order=0",
        "Mathematics (0580)":"https://papers.xtremepape.rs/index.php?dirpath=./CAIE/IGCSE/Mathematics+%280580%29/&order=0",
        "Chemistry (0620)":"https://papers.xtremepape.rs/index.php?dirpath=./CAIE/IGCSE/Chemistry+%280620%29/&order=0",
        "Biology (0610)":"https://papers.xtremepape.rs/index.php?dirpath=./CAIE/IGCSE/Biology+%280610%29/&order=0",
        "English-First Language (0500)":"https://papers.xtremepape.rs/index.php?dirpath=./CAIE/IGCSE/English+-+First+Language+%280500%29/&order=0"}

def findmarkschemepage(pdfurl):
    
    border_settings = {
        "vertical_strategy": "lines",
        "horizontal_strategy": "lines",
    }

    borderless_settings = {
        "vertical_strategy": "texts",
        "horizontal_strategy": "lines",
    }

    with pdf_memory_file as f:
        with pdfplumber.open(f) as pdf:
            # Extract text from the first page
            # for page in pdf.pages:
            #     text = page.extract_text()

                # tables = page.find_tables(table_settings=borderless_settings)

                # table_bbox = tables[0].rows[6].bbox
            
                # print(text)

            # img.original.show()
            return 1

# def findmarkschemeurl(pdfurl):

#     pdflink = "https://papers.xtremepape.rs/" + pdfurl

#     print(pdflink)

#     response = requests.get(pdflink)
#     pdf_memory_file = io.BytesIO(response.content)
    
#     borderless_settings = {
#         "vertical_strategy": "lines",
#         "horizontal_strategy": "lines",
#     }

#     with pdf_memory_file as f:
#         with pdfplumber.open(f) as pdf:
#             # Extract text from the first page
#             first_page = pdf.pages[2]
#             text = first_page.extract_text()

#             tables = first_page.find_tables(table_settings=borderless_settings)

#             table_bbox = tables[0].rows[6].bbox
        
#             # Crop to that exact table area and display it
#             cropped = first_page.crop(table_bbox)

#             print(cropped.extract_text())

#             img = cropped.to_image(resolution=150)
#             # img.original.show()
#             return img.original

# Streamlit

# @st.cache_data

st.set_page_config(page_title="IGCSE Mark Scheme Lookup")
st.title("📘 IGCSE Mark Scheme Lookup")

subject = st.selectbox( 'Subject', subjects.keys() )

url = subjects[subject]
response = requests.get(url)
soup = BeautifulSoup(response.text, 'html.parser')
pdfs = [j for j in (i.get("href") for i in soup.find_all('a')) if j.endswith('pdf') and ( j.count("_ms") > 0 or j.count("_sm") > 0 )]

dates = sorted(set([j.split("_")[1] for j in pdfs]))

date = st.selectbox( 'Date', dates )

papers = sorted(set([j.split("_")[2].replace(".pdf", "") if j.split("_")[2] == "ms.pdf" else j.split("_")[3].replace(".pdf", "") for j in pdfs if j.split("_")[1] == date]))

paper = st.selectbox( 'Paper', papers )

pdfurl = [j for j in pdfs if "_"+date in j and "_"+paper+".pdf" in j]

print(pdfurl)

pdflink = "https://papers.xtremepape.rs/" + pdfurl[0]
response = requests.get(pdflink)
pdf_memory_file = io.BytesIO(response.content)

displaylink = urllib.parse.quote(pdflink, safe=":/=?&")
st.markdown(f"[PDF Link]({displaylink})", unsafe_allow_html=True)

st.pdf(pdf_memory_file)

# response.raise_for_status() # Check for successful download

# # 2. Convert raw bytes to base64
# base64_pdf = base64.b64encode(response.content).decode('utf-8')

# # 3. Embed base64 string directly with the page modifier
# pdf_display = f'<iframe src="data:application/pdf;base64,{base64_pdf}#page={findmarkschemepage(pdfurl[0])}" width="100%" height="800px" type="application/pdf"></iframe>'
# st.markdown(pdf_display, unsafe_allow_html=True)

# st.image(findmarkschemeurl(pdfurl[0]))