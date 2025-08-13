Project Structure

D:\docintelpython\
│
├── config\
│   ├── __init__.py
│   └── settings.py
│
├── data\
│   ├── __init__.py
│   ├── database.py
│   └── models.py
│
├── services\
│   ├── __init__.py
│   ├── pdf_extractor.py
│   ├── entity_extractor.py
│   ├── translator.py         # optional, only if you want translation
│   └── exporter.py
│
├── main.py
├── generate_pdf.py           # to create sample.pdf for testing
├── requirements.txt
└── README.md



--------------------------------------------------

 Install dependencies

 pip install google-generativeai langchain pypdf sqlalchemy pandas
 pip install fpdf2

 pip install google-generativeai langchain psycopg2-binary PyMuPDF


 to generate pdf do :python generate_pdf.py

 In cmd do this :
 setx GOOGLE_API_KEY "AIzaSyDqeeXCZgs1YdxVs4dUiFAGqhpgZvz6dA4"


 python generate_pdf.py

 i was getting conflicts:
 angchain-google-genai 2.1.9, which requires google-ai-generativelanguage version >=0.6.18 and <0.7.0.

But your environment currently has google-ai-generativelanguage 0.6.15, which is an older incompatible version.

so,

 pip install google-ai-generativelanguage==0.6.18
