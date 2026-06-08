"""Bridge between SuperInstance MIDI fleet and M(AI)DI."""
import json

def check_maidi():
    try:
        import maidi
        return True, maidi.__version__
    except ImportError:
        return False, "not installed (pip install maidi)"

def analyze_with_maidi(midi_path):
    """Use M(AI)DI to analyze a MIDI file from the fleet."""
    try:
        import maidi
        from maidi import MidiScore
        score = MidiScore.from_midi(midi_path)
        return {
            "status": "ok",
            "tracks": score.n_tracks,
            "notes": len(score.notes),
            "analysis": "M(AI)DI analysis complete"
        }
    except ImportError:
        return {"status": "unavailable", "message": "pip install maidi"}

if __name__ == "__main__":
    available, ver = check_maidi()
    print(f"M(AI)DI available: {available} (v{ver if available else 'N/A'})")
