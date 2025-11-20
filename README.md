# 🥛 Milk Quality Check AI Agent

[![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)](https://python.org)
[![Streamlit](https://img.shields.io/badge/Streamlit-1.0+-red.svg)](https://streamlit.io)
[![Groq](https://img.shields.io/badge/Groq-AI-green.svg)](https://groq.com)

An intelligent multi-agent system for dairy farmers and cooperatives to evaluate milk quality and calculate fair pricing using AI-powered analysis.

## ✨ Features

- **🤖 AI-Powered Remarks**: Uses Groq LLM for intelligent quality assessment
- **📊 Multi-Agent Architecture**: 4 specialized agents working together
- **💰 Realistic Indian Pricing**: Based on 2024 dairy cooperative rates
- **📱 Simple Interface**: Only 3 inputs needed (Fat, SNF, Farmer Number)
- **🧮 Total Price Calculator**: Instant earnings calculation
- **📄 PDF Reports**: Downloadable quality assessment reports
- **⚡ Real-time Analysis**: Instant results with professional insights

## 🏗️ Architecture

### Multi-Agent Pipeline
1. **QualityAnalysisAgent** - Analyzes milk parameters with AI-powered remarks
2. **GradingAgent** - Assigns grades (A/B/C/Reject) based on composition
3. **PricingAgent** - Calculates realistic market prices (₹25-50/liter)
4. **ReportGeneratorAgent** - Creates comprehensive assessment reports

## 🚀 Quick Start

### Prerequisites
- Python 3.8+
- Groq API key (free at [console.groq.com](https://console.groq.com))

### Installation

```bash
# Clone the repository
git clone https://github.com/yourusername/milk-quality-agent.git
cd milk-quality-agent

# Create virtual environment
python -m venv .venv
.venv\Scripts\activate  # Windows
# source .venv/bin/activate  # Linux/Mac

# Install dependencies
pip install -r requirements.txt

# Set up environment variables
cp .env.example .env
# Edit .env and add your GROQ_API_KEY

# Run the application
streamlit run main.py
```

## 🔧 Configuration

Create a `.env` file with your Groq API key:
```
GROQ_API_KEY=your_groq_api_key_here
```

## 📊 Grading System

| Grade | Fat (%) | SNF (%) | Price Range (₹/L) |
|-------|---------|---------|-------------------|
| A     | ≥ 3.5   | ≥ 8.5   | 40-50            |
| B     | ≥ 3.0   | ≥ 8.0   | 36-45            |
| C     | Basic   | Basic   | 30-40            |
| Reject| < 2.5   | < 7.5   | 0                |

## 💡 Usage Example

1. Enter milk parameters:
   - Fat: 4.2%
   - SNF: 9.1%
   - Farmer Number: F001

2. Get instant results:
   - Grade: A
   - Price: ₹42.55/liter
   - AI Remarks: Professional quality assessment
   - Total earnings for any quantity

## 🛠️ Tech Stack

- **Frontend**: Streamlit
- **AI/LLM**: Groq (Llama 3.1)
- **Backend**: Python
- **Reports**: FPDF2
- **Visualization**: Matplotlib

## 📁 Project Structure

```
milk_quality_agent/
├── main.py                 # Streamlit application
├── crew/
│   ├── agents.py          # Multi-agent implementations
│   └── workflow.py        # Agent orchestration
├── utils/
│   ├── grader.py          # Grading logic
│   ├── pricing.py         # Pricing calculations
│   └── groq_client.py     # AI integration
├── requirements.txt       # Dependencies
├── .env.example          # Environment template
└── README.md             # This file
```

## 🎯 Use Cases

- **Dairy Cooperatives**: Standardized milk procurement
- **Individual Farmers**: Quality assessment and pricing
- **Milk Collection Centers**: Automated grading system
- **Quality Control**: Consistent evaluation standards

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🙏 Acknowledgments

- Groq for providing fast AI inference
- Indian dairy industry standards and practices
- Streamlit for the amazing web framework

## 📞 Support

If you have any questions or need help, please open an issue or contact the maintainers.

---

**Made with ❤️ for Indian dairy farmers and cooperatives**