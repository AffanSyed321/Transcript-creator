# Quick Start Guide - Transcript Marker Extraction

Extract precise video clips from transcripts by marking sections in a Word document.

## 🚀 One-Command Extraction

```bash
cd "/Users/affansyed/Development /Transcript_analyzer"
./run_extraction.sh "your_transcript.json" "your_clips_document.docx"
```

That's it! You'll get word-level timestamps for all marked sections.

## 📁 What You Need

1. **JSON Transcript** - Word-level timestamps from Whisper/AssemblyAI/Rev.ai
2. **Word Document** - Your transcript with `***` markers around desired clips

## ✏️ How to Mark Clips

In your Word document, wrap the sections you want with `***`:

```
Clip #1:
[00:10:26] Some context. *** This text will be extracted.
[00:10:32] All of this too...
[00:10:40] Until the closing marker. *** This won't be included.
```

See `TEMPLATE_clips_format.txt` for detailed examples.

## 📤 What You Get

- **`marker_only_clips.json`** - Clip boundaries (start/end timestamps)
- **`marker_only_extracted.txt`** - Word-by-word timestamps for editing

Example output:
```
Clip #1: Will AI take my job?
============================================================
Clip Start: 2526.29 seconds
Clip End: 2584.67 seconds

Will    2526.29    2527.13
AI      2527.13    2527.51
take    2527.51    2527.91
...
```

## 🔧 Files in This System

### You'll Use:
- **`run_extraction.sh`** - Main workflow script (run this!)
- **`extract_marked_v2.py`** - Finds marked sections and matches timestamps
- **`README.md`** - Complete documentation
- **`TEMPLATE_clips_format.txt`** - Format reference for Word docs

### External Dependency:
- **`/Users/affansyed/Transcript-creator/extract_clips.py`** - Clip extraction tool

### Example Files:
- `Will AI Take My Job？ with Karen Hao_transcript_full.json` - Sample transcript
- `Video #7 Full transcript and Clips.docx` - Sample marked document
- `marker_only_clips.json` - Sample output config
- `marker_only_extracted.txt` - Sample output with timestamps

## 🎬 Real Example

**From**: 55-minute interview
**Goal**: Extract 9 soundbites for social media
**Result**: 9 clips ranging from 6 to 179 seconds, with frame-accurate timestamps

| Clip | Title | Duration |
|------|-------|----------|
| #1 | Will AI take my job? | 58.4s |
| #2 | Is Sam Altman forming a cult | 89.7s |
| #3 | What is AGI | 6.4s |
| #4 | Why you should stop giving your data | 152.1s |
| #5 | Feature of empire | 179.1s |
| #6 | Workers in Kenya | 150.1s |
| #7 | Data needs have eclipsed social media | 55.4s |
| #8 | AI has been around since 1956 | 72.9s |
| #9 | OpenAI founded as nonprofit | 76.5s |

## ⚡ Pro Tips

- Mark full thoughts/sentences for better clips
- Use 3-5 words minimum for start/end text matching
- Check spelling matches the JSON transcript exactly
- For multiple videos, just run the script again with new files

## 🆘 Need Help?

See `README.md` for:
- Detailed step-by-step instructions
- Troubleshooting guide
- Advanced configuration options

## 🎯 For Your Next Video

1. Get transcript JSON with word timestamps
2. Copy transcript to Word doc
3. Mark desired sections with `***`
4. Run: `./run_extraction.sh transcript.json clips.docx`
5. Import `marker_only_extracted.txt` into video editor
6. Done!

---

**Created**: December 2025
**Author**: Affan Syed
**Based on**: [Transcript-creator](https://github.com/AffanSyed321/Transcript-creator)
