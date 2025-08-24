# 🌐 Website Data Downloader

A simple and elegant Streamlit web application that allows users to download website content in multiple formats (TXT, HTML, JSON) with a clean white interface.

## ✨ Features

- **Multiple Format Support**: Download website content as TXT, HTML, or JSON
- **Clean UI**: Professional white background with black text for optimal readability
- **Real-time Preview**: Preview downloaded content before saving
- **Easy Download**: One-click download functionality
- **Responsive Design**: Works on desktop and mobile devices
- **No Navigation Clutter**: Clean interface without unnecessary navigation elements

## 🚀 Quick Start

### Prerequisites

- Python 3.7 or higher
- pip package manager

### Installation

1. Clone or download this repository
2. Install required dependencies:
```bash
pip install -r requirements.txt
```

3. Run the application:
```bash
streamlit run google-dow.py
```

4. Open your browser and navigate to `http://localhost:8501`

## 📦 Dependencies

- `streamlit==1.28.1` - Web application framework
- `requests==2.31.0` - HTTP library for making web requests

## 🎯 How to Use

1. **Enter URL**: Input the website URL you want to download content from
2. **Select Format**: Choose your preferred download format:
   - **TXT**: Plain text content
   - **HTML**: Raw HTML source code
   - **JSON**: JSON data (if the URL returns JSON)
3. **Fetch & Download**: Click the button to fetch and download the content
4. **Preview**: View a preview of the downloaded content
5. **Download**: Use the download button to save the file to your device

## 🎨 UI Features

- **White Background**: Clean, professional appearance
- **Black Text**: High contrast for excellent readability
- **Consistent Styling**: Uniform design across all elements
- **Hidden Navigation**: No distracting navigation bars or menus
- **Responsive Elements**: All input fields and buttons properly styled

## 🌐 Deployment

### Streamlit Cloud

1. Push your code to GitHub
2. Connect your GitHub repository to Streamlit Cloud
3. Deploy with one click

### Local Deployment

```bash
streamlit run google-dow.py --server.port 8501
```

### Docker Deployment

Create a `Dockerfile`:
```dockerfile
FROM python:3.9-slim

WORKDIR /app
COPY requirements.txt .
RUN pip install -r requirements.txt

COPY . .

EXPOSE 8501

CMD ["streamlit", "run", "google-dow.py", "--server.port=8501", "--server.address=0.0.0.0"]
```

## 📁 Project Structure

```
website-data-downloader/
├── google-dow.py          # Main application file
├── requirements.txt       # Python dependencies
└── README.md             # Project documentation
```

## 🔧 Configuration

The application includes custom CSS styling for:
- White backgrounds on all elements
- Black text for optimal contrast
- Hidden Streamlit navigation elements
- Consistent border styling
- Professional button appearance

## 🛠️ Customization

You can modify the CSS in the `st.markdown()` section of `google-dow.py` to:
- Change color schemes
- Adjust layout spacing
- Modify button styles
- Add custom fonts

## 📝 Error Handling

The application handles various error scenarios:
- Invalid URLs
- Network timeouts
- Non-JSON responses when JSON format is selected
- HTTP error status codes

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Test thoroughly
5. Submit a pull request

## 📄 License

This project is open source and available under the MIT License.

## 🆘 Support

If you encounter any issues:
1. Check that all dependencies are installed correctly
2. Ensure you have a stable internet connection
3. Verify the URL is accessible and valid
4. Check the console for any error messages

## 🔄 Version History

- **v1.0.0**: Initial release with basic functionality
- **v1.1.0**: Added custom white/black UI styling
- **v1.2.0**: Removed navigation elements for clean deployment

---

**Made with ❤️ using Streamlit**