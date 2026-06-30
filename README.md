# Markdown Reader (md-reader) 🎙️📖

A simple and powerful command-line Markdown file reader. **md-reader** converts your `.md` files into clean text and generates high-quality audio using neural voices (via `edge-tts`), playing the content automatically.

## ✨ Features

* 📝 **Markdown Support**: Reads `.md` files, strips out Markdown formatting (tags, links, markdown characters), and extracts only the readable text.
* 🗣️ **Neural Voices**: Uses Microsoft's `edge-tts` technology to generate extremely natural-sounding voices.
* 🌍 **Multilingual**: Quick support for multiple languages through the `--lang` flag (Portuguese, English, Spanish, French, German, Italian, and Japanese).
* ⏩ **Speed Control**: Speed up or slow down the reading to your liking.
* 🎯 **Partial Reading**: Start reading from a specific line number using `--start-line`.
* 🎵 **Auto-Playback**: Generates the audio and immediately plays it in your terminal (via `ffplay`).

## 🚀 Prerequisites

To use **md-reader**, you will need to have the following installed on your system:

* Python 3.7+
* `ffmpeg` (the script uses `ffplay` to play the audio)

## 🛠️ Installation

1. Clone the repository:
```bash
git clone https://github.com/YOUR_USERNAME/md-reader.git
cd md-reader
```

2. Create and activate a virtual environment:
```bash
python3 -m venv .venv
source .venv/bin/activate
```

3. Install the dependencies:
```bash
pip install markdown beautifulsoup4 edge-tts
```

4. *(Optional)* Create a system wrapper/alias (e.g., `~/.local/bin/md-reader`) to run the program from anywhere:
```bash
#!/bin/bash
DIR="/path/to/md-reader"
$DIR/.venv/bin/python $DIR/md_reader.py "$@"
```
Don't forget to grant execution permissions: `chmod +x ~/.local/bin/md-reader`.

## 💻 Usage

Basic usage only requires the path to your markdown file:
```bash
md-reader document.md
```

### Advanced Options

```bash
usage: md-reader [-h] [--voice VOICE] [--lang LANG] [--speed SPEED] [--start-line START_LINE] file

Audio reader for Markdown files.

positional arguments:
  file                  Path to the .md file

options:
  -h, --help            Show this help message and exit.
  --voice VOICE         Voice to be used (overrides --lang). Ex: en-US-ChristopherNeural
  --lang LANG           Reading language. Supported options: pt, en, es, fr, de, it, ja. (Default: pt)
  --speed SPEED         Speed adjustment. Ex: +30%, -10%, +0% (Default: +30%)
  --start-line N        Line to start reading from, 1-indexed. (Default: 1)
```

### Practical Examples

Read an English article starting from line 15:
```bash
md-reader article.md --lang en --start-line 15
```

Read a document in Portuguese at a slower speed:
```bash
md-reader notes.md --lang pt --speed -20%
```

Choose a specific `edge-tts` voice:
```bash
md-reader text.md --voice en-GB-SoniaNeural
```

## 🤝 Contributing

Contributions are very welcome! Feel free to open *issues* for feature requests, report bugs, or submit *pull requests*.

1. Fork the Project
2. Create your Feature Branch (`git checkout -b feature/AmazingFeature`)
3. Commit your Changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the Branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## 📝 License

This project is distributed under the MIT License. See the `LICENSE` file for more information.
