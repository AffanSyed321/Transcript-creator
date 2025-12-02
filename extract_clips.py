#!/usr/bin/env python3
"""
Transcript Clip Extractor
Extracts clips from timestamped JSON transcripts with word-level precision.
"""

import json
import argparse
import sys
from pathlib import Path


def load_json_transcript(json_path):
    """Load transcript JSON file."""
    try:
        with open(json_path, 'r') as f:
            data = json.load(f)
        return data['words']
    except FileNotFoundError:
        print(f"Error: JSON file not found: {json_path}")
        sys.exit(1)
    except KeyError:
        print(f"Error: JSON file must contain 'words' array")
        sys.exit(1)


def parse_timestamp(timestamp_str):
    """Convert [HH:MM:SS] or [MM:SS] to seconds."""
    timestamp_str = timestamp_str.strip('[]')
    parts = timestamp_str.split(':')

    if len(parts) == 3:  # HH:MM:SS
        hours, minutes, seconds = map(int, parts)
        return hours * 3600 + minutes * 60 + seconds
    elif len(parts) == 2:  # MM:SS
        minutes, seconds = map(int, parts)
        return minutes * 60 + seconds
    else:
        raise ValueError(f"Invalid timestamp format: {timestamp_str}")


def find_word_timestamp(words, target_word, start_range, end_range, is_start=True):
    """Find exact timestamp for a word within a time range."""
    for word_obj in words:
        if start_range <= word_obj['start'] <= end_range:
            if word_obj['word'] == target_word or word_obj['word'].lower() == target_word.lower():
                return word_obj['start'] if is_start else word_obj['end']
    return None


def extract_clips_from_config(words, clips_config):
    """Extract clips based on configuration."""
    output = []

    for clip in clips_config:
        output.append(f"\n{clip['name']}\n{'='*60}\n")
        output.append(f"Clip Start: {clip['start']} seconds\n")
        output.append(f"Clip End: {clip['end']} seconds\n\n")

        # Extract all words in the clip range
        for word_obj in words:
            if word_obj['start'] >= clip['start'] and word_obj['end'] <= clip['end']:
                output.append(f"{word_obj['word']}\t{word_obj['start']}\t{word_obj['end']}\n")

        output.append("\n")

    return ''.join(output)


def main():
    parser = argparse.ArgumentParser(
        description='Extract clips from timestamped JSON transcripts with word-level precision.',
        epilog='Example: python extract_clips.py transcript.json clips_config.json -o clips_output.txt'
    )

    parser.add_argument('json_file', help='Path to JSON transcript file (must contain "words" array)')
    parser.add_argument('config_file', help='Path to clips configuration JSON file')
    parser.add_argument('-o', '--output', default='clips_extracted.txt',
                        help='Output file path (default: clips_extracted.txt)')

    args = parser.parse_args()

    # Load transcript
    print(f"Loading transcript from {args.json_file}...")
    words = load_json_transcript(args.json_file)
    print(f"✓ Loaded {len(words)} words")

    # Load clips configuration
    print(f"Loading clips configuration from {args.config_file}...")
    try:
        with open(args.config_file, 'r') as f:
            clips_config = json.load(f)
    except FileNotFoundError:
        print(f"Error: Config file not found: {args.config_file}")
        sys.exit(1)

    # Extract clips
    print(f"Extracting {len(clips_config)} clips...")
    output = extract_clips_from_config(words, clips_config)

    # Write output
    with open(args.output, 'w') as f:
        f.write(output)

    print(f"✓ Extracted {len(clips_config)} clips to {args.output}")


if __name__ == "__main__":
    main()
