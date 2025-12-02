# Transcript Clip Extractor

Extract precise clips from timestamped JSON transcripts with word-level accuracy.

## Features

- 📝 **Word-level precision**: Each word includes exact start and end timestamps (milliseconds)
- 🎯 **Flexible configuration**: Define clips using simple JSON config files
- ⚡ **Fast extraction**: Process large transcripts quickly
- 🔧 **Easy to use**: Simple command-line interface

## Use Cases

- Extract clips from interview transcripts for social media
- Create highlight reels from podcast transcripts
- Generate subtitle files for specific video segments
- Analyze specific portions of audio/video content

## Installation

```bash
git clone https://github.com/yourusername/transcript-clip-extractor.git
cd transcript-clip-extractor
```

No dependencies required! Uses only Python standard library.

## Quick Start

### 1. Prepare Your Transcript JSON

Your transcript must be in JSON format with a `words` array containing word-level timestamps:

```json
{
  "text": "Full transcript text...",
  "language": "English",
  "duration": 3146.807,
  "words": [
    {
      "word": "Hello",
      "start": 0.0,
      "end": 0.5
    },
    {
      "word": "world",
      "start": 0.5,
      "end": 1.0
    }
  ]
}
```

**Compatible with:**
- Whisper AI transcription output
- AssemblyAI transcripts
- Rev.ai transcripts
- Any JSON with `words` array containing `word`, `start`, `end` fields

### 2. Create a Clips Configuration File

Define your clips with precise start and end timestamps (in seconds):

```json
[
  {
    "name": "Clip #1: Introduction",
    "start": 0.0,
    "end": 30.5
  },
  {
    "name": "Clip #2: Main Discussion",
    "start": 120.75,
    "end": 245.3
  }
]
```

See `example_clips_config.json` for a complete example.

### 3. Run the Extractor

```bash
python extract_clips.py transcript.json clips_config.json -o output.txt
```

## Output Format

Each clip is extracted with word-level timestamps:

```
Clip #1: Introduction
============================================================
Clip Start: 0.0 seconds
Clip End: 30.5 seconds

Hello	0.0	0.5
world	0.5	1.0
this	1.0	1.3
is	1.3	1.5
...
```

**Format**: `WORD\tSTART_TIME\tEND_TIME`

## Command-Line Options

```
usage: extract_clips.py [-h] [-o OUTPUT] json_file config_file

positional arguments:
  json_file             Path to JSON transcript file
  config_file           Path to clips configuration JSON file

optional arguments:
  -h, --help            show this help message and exit
  -o OUTPUT, --output OUTPUT
                        Output file path (default: clips_extracted.txt)
```

## Examples

### Basic Usage

```bash
python extract_clips.py transcript.json clips_config.json
```

### Specify Custom Output File

```bash
python extract_clips.py transcript.json clips_config.json -o my_clips.txt
```

### Process Multiple Configs

```bash
python extract_clips.py interview.json highlights.json -o highlights.txt
python extract_clips.py interview.json bloopers.json -o bloopers.txt
```

## How to Find Clip Timestamps

1. **Using Video Player**: Note the timestamp where you want the clip to start/end (convert MM:SS to seconds)
2. **Using Transcript**: Search for specific words in your transcript JSON and use their timestamps
3. **Using Video Editor**: Export timecodes from your editing software

**Timestamp Conversion:**
- `00:05:30` = 5×60 + 30 = **330 seconds**
- `01:23:45` = 1×3600 + 23×60 + 45 = **5025 seconds**

## Tips & Best Practices

### Precise Clip Boundaries

The extractor includes only words that:
- **Start** at or after the clip start time
- **End** at or before the clip end time

This ensures clean clip boundaries with no word cutoffs.

### Finding Exact Word Timestamps

Use the JSON transcript to find exact word boundaries:

```python
# Example: Find when "important" appears around 120 seconds
grep -A 1 -B 1 '"word": "important"' transcript.json | grep '"start"'
```

### Handling Large Transcripts

For multi-hour transcripts, consider:
- Splitting into multiple config files by topic
- Using descriptive clip names for organization
- Extracting clips in batches

## Workflow Integration

### 1. Transcribe Audio/Video

Use any transcription service that outputs word-level timestamps:

```bash
# Example with Whisper AI
whisper audio.mp3 --model large --output_format json --word_timestamps true
```

### 2. Mark Clips

Review transcript and note timestamp ranges for clips you want.

### 3. Extract Clips

```bash
python extract_clips.py whisper_output.json clips.json -o extracted.txt
```

### 4. Use Extracted Data

- Import into video editing software
- Generate subtitle files (SRT, VTT)
- Create social media captions
- Analyze specific segments

## File Structure

```
transcript-clip-extractor/
├── extract_clips.py              # Main extraction script
├── example_clips_config.json     # Example configuration
├── README.md                      # This file
└── LICENSE                        # MIT License
```

## Troubleshooting

### "Error: JSON file must contain 'words' array"

Your transcript JSON must have a `words` array. Check your transcription service's output format.

### Empty Clips

If a clip is empty, check:
- Start time is less than end time
- Timestamps are in seconds (not milliseconds)
- Words exist in that time range in your transcript

### Missing Words at Clip Boundaries

This is intentional - words are only included if they fit completely within the clip boundaries. To include partial words, adjust your clip start/end times slightly.

## Contributing

Contributions welcome! Please feel free to submit issues or pull requests.

## License

MIT License - see LICENSE file for details.

## Author

Created for extracting precise clips from timestamped transcripts.

## Changelog

### v1.0.0 (2025-12-01)
- Initial release
- Word-level timestamp extraction
- JSON configuration support
- Command-line interface
