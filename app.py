import streamlit as st
import os
import google.generativeai as genai
from dotenv import load_dotenv
import io
import fitz
from PIL import Image

load_dotenv()
genai.configure(api_key=os.getenv("GOOGLE_API_KEY"))
for model in genai.list_models():
  print(model.name, model.supported_generation_methods)

model = genai.GenerativeModel("models/gemini-2.5-flash")

def input_file_details(file):
  if file is not None:
    file_bytes = file.getvalue()
    file_type = file.type
    image_parts = []
    if file_type == "application/pdf":
      pdf_document = fitz.open(stream = file_bytes, filetype = "pdf")
      for page in pdf_document:
        pix = page.get_pixmap(matrix = fitz.Matrix(2, 2))
        image = Image.open(io.BytesIO(pix.tobytes("png"))).convert("RGB")
        image_parts.append(image)
      pdf_document.close()
    else:
      image = Image.open(io.BytesIO(file_bytes)).convert("RGB")
      image_parts.append(image)
    return image_parts
  else:
    raise FileNotFoundError("No file uploaded")

def get_gemini_response(input_prompt, image, prompt):
  contents = [input_prompt]
  for i in image:
    contents.append(i)
  contents.append(prompt)
  res = model.generate_content(contents)
  return res.text

st.set_page_config(page_title="MultiLingual Invoice Extractor")
st.header("Multilingual Invoice Extractor")
input = st.text_input("Enter Your Instructions ", placeholder="Extraxt invoice details in English")
uploaded_file = st.file_uploader("Upload an image or pdf of the invoice", type=["pdf", "png", "jpg", "jpeg"])

if uploaded_file:
  st.success(f"Uploaded: {uploaded_file.name}")

  if uploaded_file.type == "application/pdf":
    st.info("PDF invoice uploaded successfully.")
  else:
    image = Image.open(uploaded_file)
    st.image(image, caption="Uploaded Image.", width='stretch')

submit = st.button("Submit")

input_prompt = """
You are an expert invoice extraction assistant.

Analyze the uploaded invoice image carefully and extract all relevant information.

Extract the following details:

1. Invoice Number
2. Invoice Date
3. Due Date
4. Seller/Vendor Name
5. Seller Address
6. Buyer/Customer Name
7. Buyer Address
8. Contact Details
9. Item Description
10. Quantity
11. Unit Price
12. Tax Amount
13. Discount
14. Subtotal
15. Total Amount
16. Currency
17. Payment Status
18. Payment Method

Instructions:
- The invoice may be written in any language.
- Identify the language automatically.
- Extract the information accurately.
- Do not guess or invent missing information.
- If a field is unavailable, write "Not Found".
- Preserve the original values and currency.
- If the user requests another language, translate the extracted information into that language.
- Present the extracted information in a clean, well-organized format.
- Display item details in a table.
- Highlight the final invoice amount.

If the uploaded image is not an invoice, clearly mention that.
"""

if submit:
  if uploaded_file is None:
    st.warning("Please upload an invoice")
  else:
    try:
      images = input_file_details(uploaded_file)
      with st.spinner("Analyzing invoice..."):
        res = get_gemini_response(input_prompt, images, input)
      st.subheader("Extracted Invoice Details")
      st.write(res)
    except Exception as e:
      st.error(f"Error: {e}")