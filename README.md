# Haraj Scraper 🛒 - Automated Selenium Stealth Data Miner

A robust, stealth-configured automation tool built in Python using Selenium. It dynamically scrapes, extracts, and compiles classified listing details (titles, seller names, verified contact phone numbers, and page links) from **Haraj.com.sa**—the largest e-commerce and classifieds platform in Saudi Arabia.

This project is a powerful portfolio showcase demonstrating expertise in **stealth browser automation**, **dynamic DOM handling**, **multi-fallback scraping strategies**, and **regex-based data parsing**.

---

## 🚀 Key Features

* **Stealth Scraper Configuration:** Bypasses basic bot-detection mechanisms by spoofing `navigator.webdriver`, excluding automation flags, disabling info-bars, and setting up stealth-compatible user agents.
* **Automated & Secure Interaction:** Opens the portal, inputs credentials securely, and handles login gates.
* **Dynamic Category & Regional Filtering:** Automatically navigates to specific categories (e.g., "Food & Drinks") and refines searches by region (e.g., "Jeddah") through robust text-matching dropdown algorithms.
* **Multi-Strategy Element Detection:** Uses robust element selectors and clickable fallbacks to handle dynamic layout changes on the target platform.
* **Intelligent Phone Extractor:** Includes a phone number parser that cleans digit variations (e.g., converting country codes like `+9665...`, `966...`, `5...` to normalized local formats like `05...`).
* **Continuous CSV Streaming:** Writes data instantly into `haraj_data.csv` to prevent data loss in case of unexpected execution halts.

---

## 🛠️ How It Works (Algorithmic Logic)

```mermaid
graph TD
    A[Start Scraper] --> B[Initialize Chrome with Stealth Options]
    B --> C[Perform Secure Login Gate]
    C --> D[Navigate to Food Category]
    D --> E[Filter Region: Jeddah]
    E --> F[Load Ads list on the Page]
    F --> G[Extract Ad Title, Seller Name & URL]
    G --> H[Open Ad & Click 'Show Contact' Button]
    H --> I[Parse & Format Phone Number via Regex]
    I --> J[Save Listing to CSV File]
    J --> K{Collected Target Count?}
    K -- No --> L[Load More / Go to Next Ad]
    L --> G
    K -- Yes --> M[Close Browser & Complete]
```

---

## 📁 Repository Structure

```text
haraj-scraper/
│
├── main.py               # Main scraper script (Selenium logic)
├── requirements.txt      # Project dependencies (Selenium)
├── .gitignore            # Git exclusion configuration
└── LICENSE               # MIT License
```

---

## ⚙️ Local Installation & Run

1. **Clone the repository:**
   ```bash
   git clone https://github.com/BnEhab2/haraj-scraper.git
   cd haraj-scraper
   ```

2. **Set up a Virtual Environment:**
   ```bash
   python -m venv venv
   # On Windows:
   venv\Scripts\activate
   # On macOS/Linux:
   source venv/bin/activate
   ```

3. **Install Dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Webdriver Setup:**
   * Make sure you have Google Chrome installed. The library will automatically match and download the corresponding `ChromeDriver` binary via Selenium Manager (v4+).

5. **Run the Scraper:**
   ```bash
   python main.py
   ```

---

## ⚠️ Ethical & Legal Disclaimer
This scraper is built solely for educational and research purposes. It demonstrates automated DOM interaction, dynamic parsing, and robust error fallback flows. Always comply with the Terms of Service of any target website before scraping data. The developer is not responsible for any misuse of this tool.

---

## 🛡️ License
Distributed under the MIT License. See `LICENSE` for more information.
