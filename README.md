# AI Book Name Parser 📚🤖

An intelligent book filename parser that uses AI to transform poorly formatted book filenames into clean, readable titles. Powered by local Ollama models for privacy and offline operation.

## ✨ Features

- 🔍 **Recursive directory scanning** - Processes all book files in subdirectories
- 🤖 **AI-powered name parsing** - Uses local Ollama models for intelligent book title extraction
- 🖥️ **Cross-platform compatibility** - Works on Windows, Linux, and macOS
- 🛡️ **Safe filename handling** - Automatically sanitizes book names for filesystem compatibility
- 🎯 **Multiple operation modes** - Preview, bulk rename, or interactive prompting
- 📝 **Detailed feedback** - Clear progress reporting and error handling
- 🔒 **Privacy-focused** - All processing happens locally with Ollama

## 🚀 Quick Start

### Prerequisites

1. **Python 3.8+** installed on your system
2. **[Ollama](https://ollama.ai)** running locally on port 11434
3. A compatible model (llama3, mistral, gemma, etc.)

### Installation

1. Clone this repository:

```bash
git clone https://github.com/yourusername/ai-book-name-parser.git
cd ai-book-name-parser
```

2. Install dependencies:

```bash
pip install openai
```

3. Ensure Ollama is running with a model:

```bash
ollama serve
ollama pull llama3  # or your preferred model
```

### Usage

Run the script and follow the interactive prompts:

```bash
python book_parser.py
```

You'll be asked for:

1. **Folder path** - Directory containing the files to process
2. **Rename mode** - How you want to handle the renaming

## 🎛️ Operation Modes

### Preview Mode (`[n]one`)

- **Safe default** - No files are actually renamed
- Shows what the new names would be
- Perfect for testing before making changes

### Bulk Mode (`[b]ulk`)

- **Automatic renaming** - Processes all files without prompting
- Fast processing for large collections
- Use with caution!

### Interactive Mode (`[p]rompt`)

- **User confirmation** - Asks before renaming each file
- Best of both worlds - control with convenience
- Recommended for mixed collections

## 📋 Examples

### Before Processing

```
the_great_gatsby_f_scott_fitzgerald.pdf
lotr_fellowship_ring.epub
1984_george_orwell_dystopian_novel.mobi
```

### After Processing

```
The Great Gatsby - F Scott Fitzgerald.pdf
LOTR Fellowship Ring.epub
1984 George Orwell Dystopian Novel.mobi
```

## ⚙️ Configuration

The script uses `pyproject.toml` for code quality tools:

```toml
[tool.ruff]
line-length = 120
target-version = "py38"

[tool.ruff.lint]
select = ["E", "W", "F", "I", "B", "C4", "UP"]
ignore = ["E203"]
```

## 🔧 Advanced Configuration

### Changing AI Model

Edit the model name in `book_parser.py`:

```python
response = client.chat.completions.create(
    model="mistral",  # Change to your preferred model
    messages=[{"role": "user", "content": prompt}]
)
```

### Custom Ollama Server

If running Ollama on a different host/port:

```python
client = OpenAI(
    api_key="ollama",
    base_url="http://your-host:port/v1"  # Update as needed
)
```

## 🛡️ Safety Features

### Filename Sanitization

- Removes illegal characters (`< > : " / \ | ? *`)
- Handles Windows reserved names (CON, PRN, AUX, etc.)
- Preserves file extensions
- Prevents empty filenames

### Error Handling

- Graceful AI service failures
- File permission issues
- Invalid directory paths
- Network connectivity problems

## 🤝 Contributing

We welcome contributions! Here's how to get started:

1. Fork the repository
2. Create a feature branch: `git checkout -b feature-name`
3. Make your changes
4. Run the linting tools: `ruff check . && ruff format . && mypy .`
5. Commit your changes: `git commit -am 'Add feature'`
6. Push to the branch: `git push origin feature-name`
7. Submit a pull request

### Development Setup

```bash
# Install development dependencies
pip install ruff mypy

# Run code quality checks
ruff check book_parser.py
ruff format book_parser.py
mypy book_parser.py
```

## 📝 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🙏 Acknowledgments

- **Ollama** - For providing the local AI infrastructure
- **OpenAI** - For the API compatibility layer
- **Ruff** - For blazing-fast Python linting and formatting

## 🐛 Troubleshooting

### Common Issues

**"Connection refused" errors:**

- Ensure Ollama is running: `ollama serve`
- Check if the model is available: `ollama list`

**"No content received" errors:**

- Try a different model: `ollama pull mistral`
- Check Ollama logs for detailed error information

**Permission denied errors:**

- Ensure you have write permissions to the target directory
- Run with appropriate privileges if needed

**Unicode/encoding issues:**

- The script handles most character encodings automatically
- For persistent issues, ensure your terminal supports UTF-8

## 📊 Performance

- **Processing speed**: ~1-3 seconds per file (depends on AI model)
- **Memory usage**: Minimal (streaming processing)
- **Supported file types**: Any file type (processes filename only)
- **Batch size**: Unlimited (processes one file at a time)

---

**Made with ❤️ and AI**

If you find this tool useful, please ⭐ star the repository!
