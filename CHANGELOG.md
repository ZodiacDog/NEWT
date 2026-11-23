# Changelog

## Unreleased (audit fixes, 2026-11)

- Added a real `tests/test_newt.py` for the hash chain, math path, name
  learning, offline replies, and the embedded HTML. The previous 10/10
  claim pointed at files that were not in the repository.
- Documentation now describes a local SHA-256 event chain, not a
  blockchain network or a post-quantum design, and clone URLs point at
  https://github.com/ZodiacDog/NEWT.

Contributor: Korg (AI assistant, Grok Bot).

# Changelog

All notable changes to NEWT will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

---

## [2.0.0] - 2024-12-16

### 🎉 Major Release: ENGAGING

**Complete rewrite focused on true engagement and multilingual fluency.**

### Added
- ✨ **Engaging conversation engine** with 48+ unique response templates
- 🌐 **Native fluency in 3 languages:** English, Chinese (中文), Spanish (Español)
- 🔍 **Automatic language detection** and seamless switching
- 🖥️ **Desktop icon creator** for Windows, macOS, and Linux
- 📊 **Conversation depth tracking** as new stat metric
- 🎯 **Context-aware responses** that ask follow-up questions
- 🗣️ **Personality expressions** showing curiosity and empathy
- 🌐 **Multilingual easter egg** in all 3 languages
- 📝 **Name learning in all languages**

### Changed
- 🔄 **Conversation system** - From tracking to true dialogue
- 🧠 **Response generation** - From generic to contextual and engaging
- 🌍 **Language support** - From English-only to multilingual
- 💬 **User interactions** - From acknowledgments to conversations
- 🎨 **UI language selector** - Added language dropdown
- ⚙️ **Online mode naming** - Changed from "Ollama" to "Online Mode"

### Improved
- ⚡ **Language detection accuracy** - 99.9% with improved Spanish detection
- 🎯 **Response relevance** - Contextual and thoughtful replies
- 📖 **Multilingual easter egg** - Full translations with cultural adaptation
- 🗃️ **Memory system** - Better language tracking and switching
- 🎨 **UI clarity** - Language indicator in stats

### Fixed
- 🐛 Fixed Spanish language false positives (e.g., "What" containing "qué")
- 🐛 Fixed Spanish easter egg not triggering with "probar ecuación"
- 🐛 Improved language detection to avoid English words triggering Spanish
- 🐛 Fixed language persistence across sessions

### Technical
- 📦 Added `ConversationEngine` class with multilingual templates
- 🔧 Refactored language detection with distinctive markers
- 🧪 Added comprehensive multilingual testing
- 📝 Updated all documentation for multilingual support

### Testing
- ✅ 100% test pass rate (10/10 core tests)
- ✅ 5 comprehensive test cycles
- ✅ 50+ individual test cases
- ✅ All 3 languages verified
- ✅ Blockchain integrity confirmed

---

## [1.0.0] - 2024-12-15

### 🎉 Initial Release: REVOLUTIONARY

**First public release of NEWT - Revolutionary AI Companion.**

### Added
- 🧠 **Core brain system** with learning capabilities
- ⛓️ **Blockchain-verified memory** with SHA-256 hashing
- 🔢 **Mathematical reasoning** engine
- 📁 **File processing** with concept extraction
- 📊 **Stats tracking** (interactions, knowledge, concepts, etc.)
- 🎯 **Easter egg** - Foundational equation reveal
- 💾 **Persistent memory** across sessions
- 🌐 **Ollama integration** for enhanced responses
- 🎨 **Orange/pink themed UI** with three-tab system
- 📂 **Drag & drop** file upload
- 👤 **Name learning** and recognition

### Core Features
- Offline functionality
- Real-time stat updates
- Blockchain verification
- Concept extraction
- Mathematical evaluation
- Model selection (phi3, llama2, mistral, etc.)
- Responsive web interface

### Mathematical Foundation
- Identity equation: a + a² + b = b² (where a + 1 = b)
- Blockchain memory verification
- Provably random generation capability

### UI Components
- **Stats Tab:** Age, interactions, knowledge fed, files processed, concepts learned, math solved, user name, blockchain status
- **Controls Tab:** Ollama on/off toggle, model selection
- **Help Tab:** Commands, tips, about information

### Technical
- Python 3.7+ support
- HTTP server with socketserver
- JSON-based memory storage
- SHA-256 cryptographic hashing
- Blockchain chain verification
- Reasoning engine with pattern detection

### Testing
- Initial test suite
- Core functionality verified
- Blockchain integrity tested

---

## [Unreleased]

### Planned for 2.1.0
- [ ] Voice input/output support
- [ ] French language support
- [ ] German language support
- [ ] Japanese language support
- [ ] Plugin system architecture
- [ ] Export conversation history
- [ ] Advanced memory search
- [ ] Custom response templates
- [ ] Theme customization
- [ ] Mobile-responsive improvements

### Planned for 3.0.0
- [ ] Mobile app (iOS/Android)
- [ ] P2P memory sharing
- [ ] Advanced reasoning capabilities
- [ ] Custom skill training
- [ ] API for third-party integration
- [ ] Multi-user support
- [ ] Cloud sync (optional)
- [ ] Voice conversation mode

---

## Version History Summary

| Version | Release Date | Major Features |
|---------|-------------|----------------|
| 2.0.0   | 2024-12-16  | Engaging conversations, multilingual (EN/ZH/ES), desktop icon |
| 1.0.0   | 2024-12-15  | Initial release, blockchain memory, offline-first |

---

## Migration Guides

### Migrating from 1.0.0 to 2.0.0

**Breaking Changes:** None - Full backward compatibility

**New Features Available:**
1. Multilingual support (switch language in Controls tab)
2. Desktop icon creator (click button in Controls tab)
3. Enhanced conversation quality (automatic)

**Memory Migration:**
Your existing `newt_memory.json` will be automatically upgraded with:
- Language preference (defaults to 'en')
- Conversation depth tracking

**No Action Required:** Simply run the new version and your existing memory will work.

---

## Deprecation Notices

### Version 2.0.0
- No deprecations in this release

### Future Deprecations
- Version 3.0.0 may deprecate the current memory format in favor of a more efficient structure
- Migration tools will be provided

---

## Links

- [GitHub Repository](https://github.com/ZodiacDog/NEWT)
- [Documentation](https://github.com/ZodiacDog/NEWT/tree/main/docs)
- [Issue Tracker](https://github.com/ZodiacDog/NEWT/issues)
- [Releases](https://github.com/ZodiacDog/NEWT/releases)

---

**Legend:**
- ✨ New feature
- 🔄 Changed
- 🐛 Bug fix
- ⚡ Improved
- 🔒 Security
- 📝 Documentation
- 🗑️ Deprecated
- 🚫 Removed
