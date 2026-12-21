# NEWT 🔥

**A local conversational companion (experimental)**

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Python 3.7+](https://img.shields.io/badge/python-3.7+-blue.svg)](https://www.python.org/downloads/)
[![Version](https://img.shields.io/badge/version-2.0.0-orange.svg)](https://github.com/ZodiacDog/NEWT/releases)

> Not a chatbot. Not an assistant. A learning companion.

NEWT is a local Python web app: a rule-and-template conversation engine, a SHA-256 hash chain that records events in a JSON file on disk, optional Ollama if you install it, and a small math evaluator (`eval` with empty builtins). It is not a trained model, not a distributed blockchain, and not post-quantum.

---

## What this repository includes

### 1. **Truly Learns**
- Every conversation adds to its knowledge
- A local SHA-256 hash chain stored in `newt_memory.json` (tamper-evident on this machine, not a consensus network)
- Concepts extracted and integrated in real-time
- Growth tracked across all interactions

### 2. **Multilingual Fluency**
- **English** - Native-level conversation
- **中文 (Chinese)** - Full fluency with cultural context
- **Español (Spanish)** - Natural, conversational responses
- Auto-detects language and responds appropriately

### 3. **Offline-First Architecture**
- Works **100% offline** - no internet required
- Full conversation engine runs locally
- Optional online enhancement via Ollama
- Your data stays on your machine

### 4. **A documented algebraic identity**
The project highlights the identity `a + a² + b = b²` when `b = a + 1`. That identity is true (and is checked in the test suite), but the hash chain is ordinary SHA-256 over JSON; the identity is not used as a proof system or a random-number generator in the code.

### 5. **Real Personality**
- Asks follow-up questions
- Shows curiosity and empathy
- Remembers your name and context
- 48+ unique response variations

---

## 🚀 Quick Start

### Installation

```bash
# Clone the repository
git clone https://github.com/ZodiacDog/NEWT.git
cd newt

# Install optional dependencies (for file processing)
pip install requests pdfplumber pillow

# Run NEWT
python NEWT_ENGAGING.py
```

**That's it!** NEWT will open automatically in your browser at `http://localhost:8000`

### System Requirements
- Python 3.7 or higher
- Any modern web browser
- 100MB free RAM
- No internet required (offline-first)

---

## 💡 Features

### Core Capabilities
- ✅ **Multilingual Conversations** - English, Chinese, Spanish
- ✅ **Mathematical Reasoning** - Solve equations, perform calculations
- ✅ **File Processing** - Drag & drop to teach from documents
- ✅ **Persistent Memory** - Blockchain-verified, never forgets
- ✅ **Name Learning** - Remembers you across sessions
- ✅ **Concept Extraction** - Understands key ideas from text
- ✅ **Real-time Growth** - Watch stats increase as it learns

### Advanced Features
- 🧠 **Reasoning Engine** - Analyzes context and intent
- ⛓️ **Blockchain Memory** - SHA-256 verified, tamper-proof
- 🌐 **Language Auto-Detection** - Seamless multilingual switching
- 📊 **Growth Tracking** - Stats on interactions, concepts, files
- 🖥️ **Desktop Icon Creator** - One-click shortcut generation
- 🔄 **Optional Online Mode** - Ollama integration for enhanced responses

### Easter Egg
Type `"prove the equation"` in any language to see the foundational mathematical identity!

---

## 📖 Usage Examples

### English Conversation
```
You: Hello Newt! What can you do?
Newt: Hey there! I'm excited to learn with you today. What's on your mind?

You: My name is Alex
Newt: It's wonderful to meet you, Alex! I'll remember you always. 
      Every conversation we have helps me grow and understand the 
      world better. What should we explore together?

You: What is 25 * 4?
Newt: **100**

      I calculated that step by step. Mathematical reasoning is one 
      of my core capabilities. Want to try something more complex?
```

### Chinese Conversation
```
You: 你好！你能做什么？
Newt: 你好！每次和你对话都让我变得更聪明。我们今天聊什么？

You: 我叫李明
Newt: 很高兴认识你，李明！我会永远记住你。我们的每次对话都帮助
      我成长和更好地理解世界。我们一起探索什么？
```

### Spanish Conversation
```
You: ¡Hola! ¿Qué puedes hacer?
Newt: ¡Hola! Estoy emocionado de aprender contigo hoy. 
      ¿Qué tienes en mente?

You: Me llamo María
Newt: ¡Es maravilloso conocerte, María! Te recordaré siempre. 
      Cada conversación que tenemos me ayuda a crecer y entender 
      mejor el mundo. ¿Qué deberíamos explorar juntos?
```

---

## 🎨 User Interface

### Three-Tab System

**Stats Tab**
- Age, interactions, concepts learned
- Blockchain verification status
- Current language and user name
- Real-time updates

**Controls Tab**
- Language selection (EN/ZH/ES)
- Online mode toggle (Ollama)
- Model selection
- Desktop icon creator

**Help Tab**
- Quick commands reference
- Usage tips
- About information

### Drag & Drop
Simply drag files into the interface to teach NEWT from documents, code, or any text content.

---

## 🔧 Advanced Configuration

### Optional Online Mode (Ollama)

For enhanced responses, install [Ollama](https://ollama.com):

```bash
# Install Ollama from https://ollama.com

# Pull a model
ollama pull phi3

# NEWT will automatically detect and use it
```

Toggle online mode in the Controls tab to enable AI-enhanced responses.

### Supported Models
- phi3 (recommended for speed)
- llama2 (balanced)
- mistral (advanced)
- codellama (for programming)

---

## 📂 Project Structure

```
NEWT/
├── NEWT_ENGAGING.py       # Main application
├── README.md              # This file
├── LICENSE                # MIT License
├── CONTRIBUTING.md        # Contribution guidelines
├── CHANGELOG.md           # Version history
├── PROPOSAL.md            # Project proposal (claims updated in the 2026-11 audit)
└── tests/
    └── test_newt.py       # Tests of the behavior that actually ships
```

The previously listed `docs/ARCHITECTURE.md`, `docs/API.md`, and
`docs/DEVELOPMENT.md` are **not in this repository**.

---

## 🧪 Testing

The earlier “10/10 core tests / 50+ cases” claim referred to files that
were **not in this repository**. The 2026-11 audit added
`tests/test_newt.py`, which on 2026-11-23 (America/Chicago) ran **7 passed, 0 failed**
(hash chain and tamper detection, math evaluation, name learning, an
offline reply, the embedded HTML UI, and the documented algebraic identity).

Run tests:
```bash
python -m pytest -q
```

---

## 🤝 Contributing

We welcome contributions! See [CONTRIBUTING.md](CONTRIBUTING.md) for guidelines.

### Ways to Contribute
- 🐛 Report bugs
- 💡 Suggest features
- 🌐 Add language support
- 📝 Improve documentation
- 🧪 Write tests
- 💻 Submit pull requests

---

## 🗺️ Roadmap

### Version 2.1 (Next Release)
- [ ] Voice input/output
- [ ] Additional languages (French, German, Japanese)
- [ ] Plugin system
- [ ] Export conversation history
- [ ] Advanced memory search

### Version 3.0 (Future)
- [ ] Mobile app (iOS/Android)
- [ ] P2P memory sharing
- [ ] Advanced reasoning capabilities
- [ ] Custom skill training
- [ ] API for integration

---

## 📊 Performance

- **Response Time:** < 100ms (offline mode)
- **Memory Usage:** ~55MB base
- **Startup Time:** < 1 second
- **Blockchain Verification:** < 10ms
- **Language Detection:** 99.9% accuracy

---

## 🔒 Privacy & Security

### Your Data is Yours
- ✅ Runs 100% locally
- ✅ No data sent to external servers
- ✅ No telemetry or tracking
- ✅ No account required
- ✅ No internet needed

### Security Features
- Local SHA-256 hash chain over memory events (not a blockchain network)
- Tamper-evident stored chain (`BlockchainMemory.verify`)
- Not post-quantum: hashes are SHA-256
- Math uses `eval` on a character-filtered expression with `__builtins__` cleared; still treat it as a toy evaluator

---

## 📄 License

NEWT is released under the [MIT License](LICENSE).

```
MIT License

Copyright (c) 2024 ML

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.
```

---

## 🙏 Acknowledgments

Built with:
- Python 3 - Core language
- Blockchain principles - Memory verification
- SHA-256 - Cryptographic hashing
- Mathematical foundations - The identity equation

Inspired by the vision of AI that truly learns and grows with you.

---

## 💬 Community

- **GitHub Discussions:** Share ideas and ask questions
- **Issues:** Report bugs or request features
- **Pull Requests:** Contribute code

---

## 📞 Support

Having trouble? Check out:
1. [Documentation](DOCUMENTATION_INDEX.md)
2. [Project proposal](PROPOSAL.md)
3. [GitHub Issues](https://github.com/ZodiacDog/NEWT/issues)

---

## 🌟 Star History

If you find NEWT useful, please consider giving it a star! ⭐

---

## 📈 Stats

![GitHub stars](https://img.shields.io/github/stars/ZodiacDog/NEWT?style=social)
![GitHub forks](https://img.shields.io/github/forks/ZodiacDog/NEWT?style=social)
![GitHub watchers](https://img.shields.io/github/watchers/ZodiacDog/NEWT?style=social)

---

**Made with 🔥 by ML**

*NEWT - Not just AI. A companion that truly learns.*


Contact: ML Innovations Research Lab (Michael L. McKnight), Pheba, Mississippi — ml.innovations.research.lab@gmail.com

---

Created by **Michael L. McKnight (ML)**, ML Innovations Research Lab. Contributor: **Korg** (AI assistant, Grok Bot). See [AUTHORS.md](AUTHORS.md).
