# Transcript Marker Extraction System

A workflow for extracting precise video clips from transcripts by marking desired sections in a Word document.

## Overview

This system takes a full JSON transcript (with word-level timestamps) and a Word document with marked sections (`***` markers), then extracts ONLY the marked portions with precise word-level timestamps for video editing.

## Files

### Core Scripts
- **`extract_marked_v2.py`** - Main script that finds text between `***` markers and matches to precise timestamps
- Uses **`/Users/affansyed/Transcript-creator/extract_clips.py`** - Original clip extraction tool

### Input Files
- **JSON Transcript** - Full transcript with word-level timestamps (e.g., from Whisper, AssemblyAI, Rev.ai)
  - Format: `{"text": "...", "language": "...", "duration": 123.45, "words": [{"word": "...", "start": 0.0, "end": 0.5}, ...]}`
- **Word Document with Clips** - Document containing transcript with `***` or `****` markers around desired sections

### Output Files
- **`marker_only_clips.json`** - Configuration file with precise clip boundaries
- **`marker_only_extracted.txt`** - Word-level timestamps for each marked clip

## How to Use

### Step 1: Prepare Your Word Document

In your Word document, mark the sections you want to extract using `***` or `****`:

```
Clip #1:
[00:42:04] actually talk about the bills, your job. Yeah. *** Will AI take my job?
[00:42:09] What's your stance on that? What's going to happen? I think AI can absolutely
[00:42:15] take people's jobs...
[00:42:57] AI is the solution. ***

Clip #2:
[00:10:26] do so.*** Is Sam Altman forming a cult? I've started increasingly thinking that
[00:10:32] the best way to actually understand the AI world is Dune...
[00:11:52] do for the world.*** One of the things you talk about in the
```

**Important**:
- Use `***` (3 asterisks) or `****` (4 asterisks) to mark start and end of desired sections
- Opening and closing markers must be on lines with timestamps `[HH:MM:SS]`

### Step 2: Update the Script Configuration

Open `extract_marked_v2.py` and update the manual clip definitions if needed:

```python
def extract_marked_clips_manual():
    return [
        {
            "num": 1,
            "name": "Clip Title",
            "start_text": "First few words of marked section",
            "end_text": "Last few words of marked section",
            "start_hint": 2526  # Approximate timestamp in seconds
        },
        # Add more clips...
    ]
```

### Step 3: Run the Extraction

```bash
python3 extract_marked_v2.py
```

This will:
1. Parse marked sections from Word document
2. Match text to JSON transcript for precise timestamps
3. Generate `marker_only_clips.json` configuration file

### Step 4: Extract Word-Level Timestamps

```bash
python /Users/affansyed/Transcript-creator/extract_clips.py \
  "Will AI Take My Job？ with Karen Hao_transcript_full.json" \
  "marker_only_clips.json" \
  -o "marker_only_extracted.txt"
```

## Example Output

### marker_only_clips.json
```json
[
  {
    "name": "Clip #1: Will AI take my job?",
    "start": 2526.29,
    "end": 2584.67
  },
  {
    "name": "Clip #2: Is Sam Altman forming a cult",
    "start": 627.04,
    "end": 716.74
  }
]
```

### marker_only_extracted.txt
```
Clip #1: Will AI take my job?
============================================================
Clip Start: 2526.29 seconds
Clip End: 2584.67 seconds

Will	2526.29	2527.13
AI	2527.13	2527.51
take	2527.51	2527.91
my	2527.91	2528.13
job?	2528.13	2528.61
...
```

## Quick Reference for Future Transcripts

### For a New Transcript:

1. **Convert Word doc to text** (if needed):
```bash
textutil -convert txt "Video #X Full transcript and Clips.docx" -stdout > clips_section.txt
```

2. **Update file paths in `extract_marked_v2.py`**:
   - Line ~105: Update transcript JSON path
   - Line ~48-106: Define your clips (or use auto-detection)

3. **Run extraction**:
```bash
python3 extract_marked_v2.py
python /Users/affansyed/Transcript-creator/extract_clips.py \
  "your_transcript.json" \
  "marker_only_clips.json" \
  -o "output_clips.txt"
```

## Tips

- **Be specific with text matching**: Use at least 3-5 words for start/end text to ensure accurate matching
- **Check timestamps**: If a clip isn't found, verify the exact wording in your JSON transcript
- **Search window**: The script searches ±100 seconds around hint time by default
- **Normalize text**: Script removes punctuation for matching, so "AI?" matches "AI"

## Example Use Case

**Video**: Interview about AI
**Goal**: Extract 9 soundbites for social media clips
**Process**:
1. Mark desired sections with `***` in Word doc
2. Run `extract_marked_v2.py` → Get precise timestamps
3. Run extraction → Get word-level data for video editor
4. Import into editing software with frame-accurate cuts

## Troubleshooting

### Clip not found
- Check exact wording in JSON transcript
- Increase `search_window` parameter in `find_text_sequence()` function
- Verify timestamp hints are close to actual location

### Wrong boundaries
- Use more specific start/end text (5+ words)
- Check for duplicate phrases in transcript

### Spelling differences
- Script uses "Altman" but doc says "Alman"? Update script to match JSON exactly
- Check for "OpenAI" vs "open AI", "outcompete" vs "out compete"

## System Requirements

- Python 3.6+
- Standard library only (no external dependencies)
- Transcript JSON with word-level timestamps
- macOS `textutil` (or alternative text extraction tool)

## Created

December 2025 - Affan Syed
Built on top of [Transcript-creator](https://github.com/AffanSyed321/Transcript-creator)
