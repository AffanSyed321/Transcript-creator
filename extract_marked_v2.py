#!/usr/bin/env python3
"""
Extract only the text between *** or **** markers with precise word-level timestamps
"""
import re
import json

def load_transcript(json_path):
    """Load the full transcript JSON"""
    with open(json_path, 'r', encoding='utf-8') as f:
        data = json.load(f)
    return data['words']

def normalize_word(word):
    """Normalize a word for comparison"""
    return re.sub(r'[^\w]', '', word).lower()

def find_text_sequence(words, target_sequence, start_hint, search_window=60):
    """Find a sequence of words in the transcript near a timestamp"""
    target_words = [normalize_word(w) for w in target_sequence if normalize_word(w)]

    if not target_words:
        return None

    # Find words near the hint time
    candidates = []
    for i, word_obj in enumerate(words):
        if abs(word_obj['start'] - start_hint) <= search_window:
            candidates.append((i, word_obj))

    # Try to match the sequence
    for idx, _ in candidates:
        match = True
        for j, target_word in enumerate(target_words):
            if idx + j >= len(words):
                match = False
                break
            if normalize_word(words[idx + j]['word']) != target_word:
                match = False
                break

        if match:
            return idx

    return None

def extract_marked_clips_manual():
    """Manually defined clips based on the Word document markers"""
    return [
        {
            "num": 1,
            "name": "Will AI take my job?",
            "start_text": "Will AI take my job",
            "end_text": "AI is the solution",
            "start_hint": 2526
        },
        {
            "num": 2,
            "name": "Is Sam Altman forming a cult",
            "start_text": "Is Sam Altman forming",
            "end_text": "do for the world",
            "start_hint": 626
        },
        {
            "num": 3,
            "name": "What is AGI",
            "start_text": "What is AGI and is it",
            "end_text": "companies need it to be",
            "start_hint": 1440
        },
        {
            "num": 4,
            "name": "Why you should stop giving your data",
            "start_text": "here's why you should stop",
            "end_text": "get more money",
            "start_hint": 1271
        },
        {
            "num": 5,
            "name": "Feature of empire - democratic contestation",
            "start_text": "a feature of empire is",
            "end_text": "ultimately businesses",
            "start_hint": 2105
        },
        {
            "num": 6,
            "name": "Workers in Kenya - content moderation",
            "start_text": "I was talking with workers",
            "end_text": "never comes back",
            "start_hint": 1746
        },
        {
            "num": 7,
            "name": "Data needs have eclipsed social media",
            "start_text": "the amount of data that",
            "end_text": "cannot outcompete OpenAI",
            "start_hint": 1137
        },
        {
            "num": 8,
            "name": "AI has been around since 1956",
            "start_text": "AI has been around for",
            "end_text": "Who should it serve",
            "start_hint": 227
        },
        {
            "num": 9,
            "name": "OpenAI founded as nonprofit",
            "start_text": "OpenAI was founded as a",
            "end_text": "behind closed doors",
            "start_hint": 854
        }
    ]

if __name__ == "__main__":
    print("Loading transcript...")
    words = load_transcript("/Users/affansyed/Development /Transcript_analyzer/Will AI Take My Job？ with Karen Hao_transcript_full.json")
    print(f"Loaded {len(words)} words\n")

    manual_clips = extract_marked_clips_manual()
    clips_config = []

    for clip in manual_clips:
        print(f"\nProcessing Clip #{clip['num']}: {clip['name']}")

        # Find start
        start_words = clip['start_text'].split()[:5]
        start_idx = find_text_sequence(words, start_words, clip['start_hint'], search_window=100)

        if start_idx is not None:
            # Find end (search forward from start)
            end_words = clip['end_text'].split()[-5:]
            end_idx = find_text_sequence(words, end_words, words[start_idx]['start'], search_window=500)

            if end_idx is not None:
                # Get the last word of the end sequence
                end_idx = end_idx + len(end_words) - 1
                if end_idx < len(words):
                    clips_config.append({
                        "name": f"Clip #{clip['num']}: {clip['name']}",
                        "start": words[start_idx]['start'],
                        "end": words[end_idx]['end']
                    })
                    duration = words[end_idx]['end'] - words[start_idx]['start']
                    print(f"  ✓ Found: {words[start_idx]['start']:.2f}s - {words[end_idx]['end']:.2f}s ({duration:.1f}s duration)")
                else:
                    print(f"  ✗ End index out of range")
            else:
                print(f"  ✗ Could not find end text: '{clip['end_text']}'")
        else:
            print(f"  ✗ Could not find start text: '{clip['start_text']}'")

    # Save config
    output_file = "/Users/affansyed/Development /Transcript_analyzer/marker_only_clips.json"
    with open(output_file, 'w') as f:
        json.dump(clips_config, f, indent=2)

    print(f"\n\n{'='*60}")
    print(f"Successfully extracted {len(clips_config)}/{len(manual_clips)} marked clips")
    print(f"Saved to: {output_file}")
    print(f"{'='*60}")
