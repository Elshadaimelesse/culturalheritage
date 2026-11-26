#wolKite Heritage Film
# 🎬 Wolkite Heritage Film

**Preserving Culture, Celebrating Heritage, and Sharing Wolkite's Story with the World.**

## 📖 About the Project

Wolkite Heritage Film is a documentary film production project dedicated to preserving, documenting, and promoting the cultural heritage, traditions, history, and identity of Wolkite, Ethiopia.

The project uses an organized and AI-assisted documentary production pipeline to transform cultural stories into engaging short films. It combines structured storytelling, storyboard validation, multilingual narration, and automated audio generation.

The project aims to make Wolkite's cultural heritage accessible to both local and international audiences.

## 🎯 Project Objectives

- Preserve and promote Wolkite's cultural heritage.
- Document traditional crafts, customs, history, and cultural practices.
- Create engaging documentary short films.
- Support English and Amharic narration.
- Use AI technologies to support documentary production.
- Share Wolkite's cultural identity with the world.

## ✨ Key Features

- **Storyboard Management:** Organizes documentary scenes, descriptions, and narration.
- **JSON Schema Validation:** Checks storyboard data for correctness and consistency.
- **AI Narration Generation:** Generates voice narration using Google's Gemini text-to-speech capabilities.
- **Multilingual Support:** Supports English and Amharic narration.
- **Automated Pipeline:** Organizes the documentary production workflow.
- **Audio Management:** Stores generated narration files.
- **Environment Configuration:** Manages API credentials securely through environment variables.
- **Documentation:** Provides technical documentation and production guidelines.

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Main programming language |
| JSON | Storyboard data management |
| JSON Schema | Storyboard validation |
| Google Gemini | AI-powered narration |
| Text-to-Speech | Voice generation |
| Git | Version control |
| GitHub | Project hosting and collaboration |

## 📂 Project Structure

```text
wolkite-heritage-film/
│
├── .env.example
├── .gitignore
├── requirements.txt
├── storyboard.json
├── runs.jsonl
├── DESIGN.md
├── README.md
│
├── schema/
│   └── storyboard.schema.json
│
├── pipeline/
│   ├── __init__.py
│   ├── validate.py
│   ├── narration.py
│   └── assemble.py
│
└── outputs/
    └── audio/
```

## 🚀 Installation and Setup

### Prerequisites

- Python 3.10 or later
- pip
- Git
- Google Gemini API key

### 1. Clone the Repository

```bash
git clone https://github.com/Elshadaimelesse/culturalheritage.git
```

### 2. Navigate to the Project

```bash
cd culturalheritage
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

Alternatively, install the validation dependency:

```bash
pip install jsonschema
```

### 4. Configure Environment Variables

Create a `.env` file based on `.env.example`.

```env
GOOGLE_API_KEY=your_google_api_key_here
GEMINI_TTS_MODEL=your_configured_tts_model
GEMINI_TTS_VOICE=Aoede
```

Replace the placeholder with your own API key.

**Important:** Never commit your actual `.env` file or expose API credentials publicly.

## ⚙️ Running the Pipeline

### Step 1: Validate the Storyboard

```bash
python pipeline/validate.py
```

Validates storyboard data against the JSON schema.

### Step 2: Generate Narration

```bash
python pipeline/narration.py
```

Generates documentary narration using the configured text-to-speech service.

### Step 3: Assemble the Documentary

```bash
python pipeline/assemble.py
```

Runs the documentary assembly workflow.

*Note: Actual outputs depend on the implemented functionality of each pipeline module.*

## 🌍 Cultural Significance

Wolkite has a rich cultural identity shaped by its traditions, history, communities, and cultural practices.

This project uses digital storytelling and modern AI technologies to help preserve cultural knowledge, document traditional heritage, and share local stories with future generations.

## 🔐 Security

- API keys are stored in environment variables.
- Sensitive configuration files are excluded from version control.
- `.env.example` provides a template without exposing credentials.

## 👨‍💻 Developer

**Elshadai Melesse**

GitHub: [@Elshadaimelesse](https://github.com/Elshadaimelesse)

## 📜 License

This project is intended for educational, cultural preservation, and documentary production purposes.

A formal open-source license can be added to the repository if the project is intended for public reuse.

## ❤️ Acknowledgment

Dedicated to the preservation, celebration, and promotion of Wolkite's cultural heritage.

**Wolkite Heritage Film — Keeping Our Heritage Alive Through Digital Storytelling.**
Pipeline and documentation workspace for producing documentary short films celebrating traditional kite craft and heritage.

## Quickstart

```bash
pip install jsonschema
python pipeline/validate.py
python pipeline/assemble.py
```
