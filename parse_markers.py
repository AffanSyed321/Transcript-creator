#!/usr/bin/env python3
"""
Parse Word document clips section to extract only text between *** markers
"""
import re
import json

def parse_timestamp(ts_str):
    """Convert [HH:MM:SS] or [MM:SS] to seconds"""
    ts_str = ts_str.strip('[]')
    parts = ts_str.split(':')
    if len(parts) == 3:
        h, m, s = parts
        return int(h) * 3600 + int(m) * 60 + int(s)
    elif len(parts) == 2:
        m, s = parts
        return int(m) * 60 + int(s)
    return 0

def extract_marker_boundaries(text_file):
    """Extract start and end timestamps for text between *** markers"""
    with open(text_file, 'r', encoding='utf-8') as f:
        content = f.read()

    clips = []
    clip_pattern = r'Clip #(\d+):(.*?)\n\n(?=Clip #|\Z)'

    for match in re.finditer(clip_pattern, content, re.DOTALL):
        clip_num = match.group(1)
        clip_content = match.group(2)

        # Find all timestamps and text
        lines = clip_content.split('\n')

        start_ts = None
        end_ts = None
        clip_name = ""
        in_marker = False

        for line in lines:
            # Check for timestamp
            ts_match = re.search(r'\[(\d{2}:\d{2}:\d{2})\]', line)

            # Check for opening markers
            if '***' in line or '****' in line:
                if not in_marker:
                    # Opening marker
                    if ts_match:
                        start_ts = parse_timestamp(ts_match.group(1))
                    # Extract clip name from the line with opening marker
                    marker_text = re.split(r'\*{3,4}', line)
                    if len(marker_text) > 1:
                        clip_name = marker_text[1].strip().split('.')[0].strip()
                        # Remove leading "Is" or "What" if it's just a fragment
                        if not clip_name:
                            clip_name = f"Clip #{clip_num}"
                    in_marker = True
                else:
                    # Closing marker
                    if ts_match:
                        end_ts = parse_timestamp(ts_match.group(1))
                    in_marker = False

        if start_ts is not None and end_ts is not None:
            clips.append({
                "name": f"Clip #{clip_num}: {clip_name}" if clip_name else f"Clip #{clip_num}",
                "start": float(start_ts),
                "end": float(end_ts)
            })

    return clips

if __name__ == "__main__":
    clips = extract_marker_boundaries("/Users/affansyed/Development /Transcript_analyzer/clips_section.txt")

    output_file = "/Users/affansyed/Development /Transcript_analyzer/marker_clips_config.json"
    with open(output_file, 'w') as f:
        json.dump(clips, f, indent=2)

    print(f"Extracted {len(clips)} clips with marker boundaries:")
    for clip in clips:
        print(f"  {clip['name']}: {clip['start']}s - {clip['end']}s")
    print(f"\nSaved to: {output_file}")
