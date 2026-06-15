# DevBox

A lightweight CLI developer toolbox that packs common development utilities into one command.

## Installation

```bash
pip install devbox
```

Or install from source:

```bash
git clone https://github.com/your-username/devbox.git
cd devbox
pip install -e .
```

## Usage

```
devbox --help
```

### Timestamp Tools (`devbox ts`)

```bash
# Current Unix timestamp
devbox ts now
# => 1718400000

# Timestamp → readable time
devbox ts to-time 1718400000
# => 2024-06-15 08:00:00

# Readable time → timestamp
devbox ts to-ts "2024-06-15 08:00:00"
# => 1718400000

# Options: --ms (milliseconds), --utc (UTC mode)
```

### Encoding / Decoding (`devbox enc`)

```bash
# Base64 encode
devbox enc b64 "hello"
# => aGVsbG8=

# Base64 decode
devbox enc b64 "aGVsbG8=" --decode
# => hello

# URL encode / decode
devbox enc url "hello world"
# => hello%20world
```

### JSON Formatting (`devbox fmt`)

```bash
# Pretty-print JSON from pipe
echo '{"a":1,"b":[2,3]}' | devbox fmt json
# => {
#      "a": 1,
#      "b": [2, 3]
#    }

# Format a JSON file
devbox fmt json data.json

# Validate only
devbox fmt json data.json --validate
```

### Hash Calculation (`devbox hash`)

```bash
# String hash
devbox hash md5 "hello"
# => 5d41402abc4b2a76b9719d911017c592

# File hash
devbox hash sha256 ./file.bin

# Uppercase output
devbox hash sha256 "hello" --upper
```

### Text Statistics (`devbox stat`)

```bash
# File stats
devbox stat file README.md
# =>   Lines: 42
#      Words: 156
#      Chars: 1234
#      Bytes: 1234

# Line count only
devbox stat file README.md --lines

# Pipe support
cat data.csv | devbox stat
```

### Random Generation (`devbox gen`)

```bash
# Random password (16 chars, secure)
devbox gen password
# => xK9#mP2$vL7nQ4@w

# Custom length, no symbols
devbox gen password --length 32 --no-symbols

# UUID v4
devbox gen uuid
# => 550e8400-e29b-41d4-a716-446655440000

# Random string
devbox gen string --length 8 --charset hex
# => a3f8c012
```

## Requirements

- Python 3.9+
- `click` (automatically installed)

## License

MIT
