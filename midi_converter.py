import json
import sys
import mido

def midi_to_json(midi_path, json_path):
    mid = mido.MidiFile(midi_path)
    data = {
        "ticks_per_beat": mid.ticks_per_beat,
        "type": mid.type,
        "tracks": []
    }
    
    for track in mid.tracks:
        track_data = {
            "name": track.name,
            "events": []
        }
        for msg in track:
            # Convert every MIDI message into a dictionary
            track_data["events"].append(msg.dict())
        data["tracks"].append(track_data)
        
    with open(json_path, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2)
    print(f"Converted '{midi_path}' -> '{json_path}'")

def json_to_midi(json_path, midi_path):
    with open(json_path, "r", encoding="utf-8") as f:
        data = json.load(f)
        
    mid = mido.MidiFile(
        type=data.get("type", 1),
        ticks_per_beat=data.get("ticks_per_beat", 480)
    )
    
    for track_data in data["tracks"]:
        track = mido.MidiTrack()
        for event in track_data["events"]:
            msg_type = event.pop("type")
            if msg_type in mido.messages.SPEC_BY_TYPE:
                msg = mido.Message(msg_type, **event)
            else:
                msg = mido.MetaMessage(msg_type, **event)
            track.append(msg)
        mid.tracks.append(track)
        
    mid.save(midi_path)
    print(f"Converted '{json_path}' -> '{midi_path}'")

if __name__ == "__main__":
    if len(sys.argv) != 4 or sys.argv[1] not in ("to_json", "to_midi"):
        print("Usage:")
        print("  python midi_converter.py to_json input.mid output.json")
        print("  python midi_converter.py to_midi input.json output.mid")
        sys.exit(1)
        
    mode, input_file, output_file = sys.argv[1], sys.argv[2], sys.argv[3]
    if mode == "to_json":
        midi_to_json(input_file, output_file)
    else:
        json_to_midi(input_file, output_file)
