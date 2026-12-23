# 🌍 Multilingual Invoice Extractor

An AI-powered Multilingual Invoice Extractor built using **Python, Streamlit, and Google Gemini AI**. This application analyzes invoice images, extracts important invoice information, and presents the results in a structured format. It supports invoices written in multiple languages and allows users to request extracted information in their preferred language.

## 🚀 Features

- **Multilingual Invoice Extraction:** Analyze invoices written in different languages.
- **AI-Powered Analysis:** Uses Google Gemini 2.5 Flash for intelligent invoice processing.
- **Image Upload:** Upload invoice images in PNG, JPG, and JPEG formats.
- **Structured Data Extraction:** Extract important invoice details, including:
  - Invoice Number
  - Invoice Date and Due Date
  - Seller and Buyer Details
  - Item Descriptions
  - Quantity and Unit Price
  - Tax and Discount
  - Subtotal and Total Amount
  - Currency
  - Payment Status and Method
- **Language Support:** Request extracted information in your preferred language.
- **Interactive Interface:** Simple and user-friendly Streamlit application.

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Backend programming |
| Streamlit | Web application interface |
| Google Gemini 2.5 Flash | AI-powered invoice analysis |
| Google Generative AI | Gemini API integration |
| Pillow (PIL) | Image processing |
| python-dotenv | Environment variable management |
| uv | Python package and environment management |

## 📁 Project Structure

```text
Multilingual-Invoice-Extractor/
│
├── app.py
├── .env
├── .gitignore
├── pyproject.toml
├── uv.lock
└── README.md
```

## ⚙️ Installation and Setup

### 1. Clone the Repository

```bash
git clone <your-github-repository-url>
```

### 2. Navigate to the Project Directory

```bash
cd Multilingual-Invoice-Extractor
```

### 3. Create a Virtual Environment

```bash
uv venv
```

### 4. Activate the Virtual Environment

**Windows:**

```bash
.venv\Scripts\activate
```

**Linux / macOS:**

```bash
source .venv/bin/activate
```

### 5. Install Dependencies

Install the required packages using uv:

```bash
uv add streamlit python-dotenv google-generativeai Pillow
```

Alternatively, if the repository already contains `pyproject.toml` and `uv.lock`, install the project dependencies using:

```bash
uv sync
```

### 6. Configure Gemini API Key

Create a `.env` file in the project root directory.

Add your Google Gemini API key:

```env
GOOGLE_API_KEY=your_google_gemini_api_key
```

Get your API key from [Google AI Studio](https://aistudio.google.com/).

**Important:** Never upload your `.env` file or expose your API key on GitHub.

### 7. Run the Application

```bash
uv run streamlit run app.py
```

The application will open in your browser.

## 🔄 How It Works

1. **Upload Invoice:** Upload an invoice image in PNG, JPG, or JPEG format.
2. **Image Processing:** The application reads the uploaded image.
3. **User Instructions:** Enter a prompt specifying the preferred output language or extraction requirements.
4. **Gemini AI Analysis:** The image and instructions are sent to Google Gemini 2.5 Flash.
5. **Information Extraction:** Gemini identifies the invoice details and extracts the relevant information.
6. **Display Results:** The extracted information is displayed in a structured format through Streamlit.

## 💡 Example Use Case

A user uploads an invoice written in Hindi and enters:

```text
Extract all invoice details and provide the output in English.
```

The application analyzes the invoice and returns the available information in English, including vendor details, invoice number, item descriptions, taxes, and total amount.

## 🔮 Future Enhancements

- Support for PDF invoice uploads.
- Batch invoice processing.
- Export extracted information to Excel and CSV.
- Download extracted invoice details as PDF.
- Database integration for invoice storage.
- Invoice validation and duplicate detection.
- Improved handling of handwritten invoices.

## 🔐 Environment Variables

| Variable | Description |
|---|---|
| `GOOGLE_API_KEY` | Google Gemini API key |

## 👩‍💻 Author

**Your Name**

Developed as a Generative AI project using Python, Streamlit, and Google Gemini.

---

⭐ If you find this project useful, consider giving it a star on GitHub!