# Bounty Framework 🕵️‍♂️

**The Ultimate All-in-One Bug Bounty Automation Framework**

> **Currently in Stage 1: Advanced Subdomain Discovery** - Building the most comprehensive subdomain enumeration tool before expanding to full reconnaissance automation.

![Python](https://img.shields.io/badge/Python-3.8%2B-blue)
![Docker](https://img.shields.io/badge/Docker-Ready-important)
![Contributions](https://img.shields.io/badge/Contributions-Welcome-brightgreen)

## 🎯 Project Vision

Bounty Framework aims to be the **single platform** for bug bounty hunters that automates the entire reconnaissance process from subdomain discovery to vulnerability scanning. We're starting with building the most advanced subdomain discovery module available.

## 📋 Current Focus: Stage 1 - Subdomain Discovery

We're currently focused on building the most comprehensive subdomain discovery system with multiple techniques:

### ✅ Implemented Sources
- **Certificate Transparency** (crt.sh)
- **Chaos Project** database
- **AlterX** permutations engine
- HTTP status checking for alive subdomains

### 🔄 Coming Soon in Stage 1
- **AMAS** (Absolute Maximum Asset Scraping)
- **Shodan/Shosubgo** integration
- **Reverse WHOIS** using company emails
- **DNS brute-forcing** modules
- **Archive.org** historical data
- **GitHub** code search for subdomains
- **Cloud enumeration** (AWS, Azure, GCP buckets)
- **JLDX** and other advanced permutation techniques

## 🚀 Getting Started

### Docker Installation (Recommended)

```bash
# Clone the repository
git clone https://github.com/yourusername/bounty-framework.git
cd bounty-framework

# Build the Docker image
docker build -t bounty-framework -f docker/Dockerfile .

# Run against a target
docker run -v $(pwd)/output:/app/output bounty-framework \
  --domain example.com \
  --tools crtsh,chaos,alterx \
  --output detailed
```

### Python Installation

```bash
# Clone the repository
git clone https://github.com/yourusername/bounty-framework.git
cd bounty-framework

# Install requirements
pip install -r requirements.txt

# Run the tool
python main.py --domain example.com --tools crtsh,chaos,alterx
```

## 📊 Output

Results are saved in the `output/` directory with multiple formats:
- `subdomains.txt` - Plain list of discovered subdomains
- `alive_subdomains.txt` - Subdomains with active HTTP services
- `detailed_report.json` - Comprehensive data with sources and metadata

## 🛠️ Technical Architecture

The framework is built with modularity in mind:
```
bounty-framework/
│── docker/
│   ├── Dockerfile
│   └── requirements.txt
│── src/
│   ├── main.py
│   ├── config.yaml
│   ├── tools/
│   │   ├── crtsh.py
│   │   ├── chaos.py
│   │   ├── amass.py
│   │   ├── alterx_ffuf.py
│   │   ├── shodan.py
│   │   ├── shosubgo.py
│   │   └── reversewhois.py
│   └── utils/
│       ├── merger.py
│       ├── alive.py
│       └── logger.py
│── output/
│── tests/
│── .gitignore
│── README.md
│── LICENSE
```

## 🤝 How to Contribute

We welcome contributions! Here's how you can help:

### Immediate Needs for Stage 1 (Subdomain Discovery)
1. **Add new subdomain sources**: Implement additional enumeration techniques
2. **Improve permutation algorithms**: Enhance AlterX or add new permutation engines
3. **Docker optimization**: Help with multi-arch builds and dependency management
4. **Output formatting**: Create better reports and export formats
5. **Performance optimization**: Make the enumeration faster and more efficient

### Future Module Development
- Port scanning and service detection
- Vulnerability scanning integrations
- Automated reporting system
- Web application fingerprinting
- Content discovery modules

### Contribution Process
1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

## 📅 Development Roadmap

### Stage 1: Advanced Subdomain Discovery (Current)
- Comprehensive subdomain enumeration using 10+ techniques
- Intelligent permutation and brute-forcing
- Results correlation and deduplication
- Dockerized environment

### Stage 2: Reconnaissance Expansion
- Port scanning and service detection
- Technology fingerprinting
- Screenshotting and web crawling
- Data aggregation and visualization

### Stage 3: Vulnerability Assessment
- Automated vulnerability scanning
- Common misconfigurations detection
- Priority assessment of findings

### Stage 4: Reporting & Automation
- Automated report generation
- Continuous monitoring capabilities
- Integration with bug bounty platforms

## ⚠️ Important Notes

- This tool is for **educational purposes and authorized testing only**
- Always get proper permission before testing any target
- The project is in active development - some features may be unstable
- Currently tested on Linux/AMD64 and Mac/ARM platforms

## 📝 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🆘 Support

For support, bug reports, or feature requests, please open an issue on GitHub.

---

**Remember**: With great power comes great responsibility. Use this tool only on targets you have explicit permission to test.

---

*Bounty Framework - Building the future of bug bounty automation, one module at a time.*
