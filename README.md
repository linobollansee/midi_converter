# MIDI Converter

A simple Python command-line utility to convert MIDI files (`.mid`) to JSON (`.json`) and JSON files back to MIDI format.

The converter uses the [Mido](https://mido.readthedocs.io/) Python library to read, process, and generate MIDI files.

## Features

- **MIDI to JSON:** Converts MIDI files into structured, human-readable JSON.
- **JSON to MIDI:** Reconstructs MIDI files from JSON data.
- **Track preservation:** Retains MIDI track names and their associated events.
- **Event preservation:** Stores MIDI messages and meta messages, including their attributes.
- **Timing information:** Preserves the MIDI file type and ticks per beat.
- **Command-line interface:** Supports conversion through simple terminal commands.

## Requirements

- Python 3.8 or later
- Mido

## Installation

1. Clone the repository:

   ```bash
   git clone https://github.com/your-username/your-repository.git
   cd your-repository
   ```

2. Install the required dependency:

   ```bash
   pip install mido
   ```

## Usage

The script accepts three command-line arguments:

```bash
python midi_converter.py <mode> <input_file> <output_file>
```

There are two supported conversion modes.

### 1. Convert MIDI to JSON

Use `to_json` to convert a MIDI file into JSON format.

```bash
python midi_converter.py to_json input.mid output.json
```

**Example:**

```bash
python midi_converter.py to_json song.mid song.json
```

The resulting JSON contains:
- MIDI file type
- Ticks per beat
- Track names
- MIDI events and their attributes

### 2. Convert JSON to MIDI

Use `to_midi` to convert a JSON file back into MIDI format.

```bash
python midi_converter.py to_midi input.json output.mid
```

**Example:**

```bash
python midi_converter.py to_midi song.json reconstructed.mid
```

The script reconstructs the MIDI tracks and messages and saves the resulting MIDI file.

## JSON Structure

The generated JSON follows this structure:

```json
{
  "ticks_per_beat": 480,
  "type": 1,
  "tracks": [
    {
      "name": "Piano",
      "events": [
        {
          "type": "note_on",
          "channel": 0,
          "note": 60,
          "velocity": 100,
          "time": 0
        },
        {
          "type": "note_off",
          "channel": 0,
          "note": 60,
          "velocity": 0,
          "time": 480
        }
      ]
    }
  ]
}
```

### JSON Fields

| Field | Description |
|---|---|
| `ticks_per_beat` | Number of MIDI ticks per beat. |
| `type` | MIDI file type (0, 1, or 2). |
| `tracks` | Collection of MIDI tracks. |
| `name` | Name of the MIDI track. |
| `events` | List of MIDI messages and meta messages. |
| `type` (event) | MIDI message type, such as `note_on`, `note_off`, or `set_tempo`. |
| `time` | Delta time in MIDI ticks relative to the previous event. |

**Note:** The JSON structure stores event times as delta times, matching the MIDI file representation.

## Project Structure

```text
.
├── midi_converter.py
├── README.md
├── input.mid
├── output.json
└── reconstructed.mid
```

## Error Handling

The script currently relies on Python and Mido's built-in exceptions for handling errors.

Common issues include:

- **Missing dependency:** Install Mido using `pip install mido`.
- **Invalid input file:** Ensure the input file exists and is a valid MIDI or JSON file.
- **Invalid command:** Use either `to_json` or `to_midi` as the conversion mode.
- **Invalid JSON structure:** Ensure the JSON contains the expected `tracks` and `events` fields.

## Limitations

- The JSON file must follow the structure expected by the converter.
- The converter does not validate MIDI event data before reconstruction.
- Conversion requires valid MIDI message attributes.
- The JSON conversion process is intended to preserve MIDI event information, not provide a human-friendly musical notation representation.

---

**Built with Python and [Mido](https://mido.readthedocs.io/).**
