# Shodan Security Tools

A collection of security research and network reconnaissance tools using the Shodan API.

## ⚠️ Disclaimer
These tools are for educational and authorized security research purposes only. Always ensure you have proper authorization before scanning or accessing any systems.

## Features

### 🔍 Network Discovery Tools
- **shodan_search.py** - Advanced Shodan search queries with screenshot detection
- **master_shodan.sh** - Automated batch scanning and analysis script

### 📊 Analysis Tools  
- **basic-stats.csv** - Statistical analysis output
- **org-product-stats.csv** - Organizational and product breakdowns
- **content-analysis.txt** - Content classification results

## Setup

1. **Install Dependencies**
   ```bash
   pip install shodan python-dotenv
   ```

2. **Configure API Key**
   Create a `.env` file in the project root:
   ```bash
   SHODAN_API_KEY=your_api_key_here
   ```
   
   Get your API key from: https://account.shodan.io/

3. **Run Basic Search**
   ```bash
   python shodan_search.py
   ```

## Usage Examples

### Basic Network Reconnaissance
```bash
# Search for specific services
python shodan_search.py --query "apache"

# Search with screenshot detection
python shodan_search.py --screenshots
```

### Batch Processing
```bash
# Run comprehensive scan
./master_shodan.sh target_list.txt
```

## File Structure
```
├── shodan_search.py          # Main search tool
├── master_shodan.sh          # Batch processing script
├── basic-stats.csv          # Output statistics
├── org-product-stats.csv    # Organizational analysis
├── content-analysis.txt     # Content classification
├── vacation-snaps.json.gz   # Compressed results archive
└── README.md               # This file
```

## Security Considerations

- 🔐 **Never commit API keys** to version control
- 🎯 **Only scan authorized targets**
- 📋 **Follow responsible disclosure** for any findings
- ⚖️ **Comply with local laws** and regulations

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests if applicable
5. Submit a pull request

## License

MIT License - See LICENSE file for details

## Author

**Gabriel Tenorio** - [TENET Tech](https://tenetx.me)
- GitHub: [@Archangel13GTL](https://github.com/Archangel13GTL)
- Email: tenet.gt@gmail.com

---
*Built with ❤️ for the security research community*
