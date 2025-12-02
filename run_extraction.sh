#!/bin/bash
# Quick script to run the full marker extraction workflow

set -e  # Exit on error

echo "=================================================="
echo "   Transcript Marker Extraction Workflow"
echo "=================================================="
echo ""

# Check if transcript file is provided
if [ -z "$1" ]; then
    echo "Usage: ./run_extraction.sh <transcript.json> [word_doc.docx]"
    echo ""
    echo "Example:"
    echo "  ./run_extraction.sh 'Will AI Take My Job？ with Karen Hao_transcript_full.json' 'Video #7 Full transcript and Clips.docx'"
    echo ""
    exit 1
fi

TRANSCRIPT_JSON="$1"
WORD_DOC="${2:-}"
OUTPUT_PREFIX="${3:-marker_only}"

# Set working directory
WORK_DIR="/Users/affansyed/Development /Transcript_analyzer"
cd "$WORK_DIR"

echo "Step 1: Converting Word document to text (if provided)..."
if [ -n "$WORD_DOC" ]; then
    textutil -convert txt "$WORD_DOC" -stdout 2>/dev/null | sed -n '/^Clip #/,$p' > clips_section.txt
    echo "✓ Converted to clips_section.txt"
else
    echo "⊘ Skipping (no Word doc provided, using existing clips_section.txt)"
fi
echo ""

echo "Step 2: Extracting marked sections and finding precise timestamps..."
python3 extract_marked_v2.py
echo ""

echo "Step 3: Extracting word-level timestamps using Transcript-creator..."
python /Users/affansyed/Transcript-creator/extract_clips.py \
    "$TRANSCRIPT_JSON" \
    "${OUTPUT_PREFIX}_clips.json" \
    -o "${OUTPUT_PREFIX}_extracted.txt"
echo ""

echo "=================================================="
echo "✓ COMPLETE!"
echo "=================================================="
echo ""
echo "Output files:"
echo "  - ${OUTPUT_PREFIX}_clips.json (clip configuration)"
echo "  - ${OUTPUT_PREFIX}_extracted.txt (word-level timestamps)"
echo ""
echo "Total clips extracted: $(grep -c "^Clip #" "${OUTPUT_PREFIX}_extracted.txt" || echo "0")"
echo ""
