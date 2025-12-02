#!/usr/bin/env python3
"""
Extract only the text between *** or **** markers and find precise timestamps
"""
import re
import json

def load_transcript(json_path):
    """Load the full transcript JSON"""
    with open(json_path, 'r', encoding='utf-8') as f:
        data = json.load(f)
    return data['words'], data['text']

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

def find_word_in_transcript(words, target_word, start_time_hint, search_range=30):
    """Find a specific word near a given timestamp"""
    target_word = target_word.strip().strip('.,!?;:').lower()

    # Search in a range around the hint time
    for word_obj in words:
        if (abs(word_obj['start'] - start_time_hint) <= search_range and
            word_obj['word'].strip().strip('.,!?;:').lower() == target_word):
            return word_obj
    return None

def extract_marked_text(clips_file):
    """Extract text portions that are between *** or **** markers"""
    with open(clips_file, 'r', encoding='utf-8') as f:
        content = f.read()

    marked_sections = []

    # Split into clips
    clip_blocks = re.split(r'Clip #(\d+):', content)[1:]  # Skip first empty element

    for i in range(0, len(clip_blocks), 2):
        clip_num = clip_blocks[i]
        clip_content = clip_blocks[i+1] if i+1 < len(clip_blocks) else ""

        # Find all text between *** markers
        # Pattern: *** or **** followed by text, ending with *** or ****
        marker_pattern = r'\*{3,4}(.*?)\*{3,4}'
        matches = re.findall(marker_pattern, clip_content, re.DOTALL)

        if matches:
            for match_text in matches:
                # Get timestamp hint from the line containing the opening marker
                ts_match = re.search(r'\[(\d{2}:\d{2}:\d{2})\]', clip_content)
                start_hint = parse_timestamp(ts_match.group(1)) if ts_match else 0

                # Clean up the extracted text
                clean_text = re.sub(r'\[\d{2}:\d{2}:\d{2}\]', '', match_text)
                clean_text = ' '.join(clean_text.split())

                if clean_text.strip():
                    marked_sections.append({
                        'clip_num': clip_num,
                        'text': clean_text.strip(),
                        'start_hint': start_hint
                    })

    return marked_sections

if __name__ == "__main__":
    print("Parsing marked sections from Word document...")
    marked_sections = extract_marked_text("/Users/affansyed/Development /Transcript_analyzer/clips_section.txt")

    print(f"\nFound {len(marked_sections)} marked sections:")
    for section in marked_sections:
        preview = section['text'][:100] + "..." if len(section['text']) > 100 else section['text']
        print(f"\nClip #{section['clip_num']}")
        print(f"  Start hint: {section['start_hint']}s")
        print(f"  Text: {preview}")

    # Load transcript to match
    print("\n\nLoading full transcript...")
    words, full_text = load_transcript("/Users/affansyed/Development /Transcript_analyzer/Will AI Take My Job？ with Karen Hao_transcript_full.json")
    print(f"Loaded {len(words)} words")

    # Now try to find precise timestamps for each marked section
    clips_config = []
    for section in marked_sections:
        # Get first few words to search for
        text_words = section['text'].split()[:5]
        first_word = text_words[0] if text_words else ""

        # Find in transcript
        word_obj = find_word_in_transcript(words, first_word, section['start_hint'])

        if word_obj:
            # Find end by searching for last words
            end_words = section['text'].split()[-5:]
            last_word = end_words[-1] if end_words else ""
            end_word_obj = find_word_in_transcript(words, last_word, section['start_hint'], search_range=300)

            if end_word_obj:
                clips_config.append({
                    "name": f"Clip #{section['clip_num']} (marked section)",
                    "start": word_obj['start'],
                    "end": end_word_obj['end']
                })
                print(f"\n✓ Clip #{section['clip_num']}: {word_obj['start']}s - {end_word_obj['end']}s")

    # Save config
    output_file = "/Users/affansyed/Development /Transcript_analyzer/precise_marker_clips.json"
    with open(output_file, 'w') as f:
        json.dump(clips_config, f, indent=2)

    print(f"\n\nSaved {len(clips_config)} clips to: {output_file}")
