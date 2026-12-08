# AGENTS.md

Guidance for AI coding agents writing Python that uses this library to talk to
a Blues Notecard, on Linux, Raspberry Pi, macOS, Windows, MicroPython or
CircuitPython. To change the library itself, see
[Working on this repository](#working-on-this-repository).

- Package: `note-python` on PyPI, imported as `notecard`.
- Prefer retrieval to memory. Take every request, argument and response field
  name from the Notecard API reference or the Blues Expert MCP below, never
  from training data.

## Install

- `pip install note-python`
- On Linux and macOS, `import notecard` also needs `python-periphery`, even
  for Serial, and `note-python` doesn't install it. Serial ports need
  `pyserial`: `pip install python-periphery pyserial`.
- MicroPython and CircuitPython: copy the library's `notecard` directory to
  `lib/notecard` on the device.

## Initialize

Create the port object, then pass it to `OpenSerial` or `OpenI2C` once, before
any request.

```python
import notecard

# I2C on Linux or Raspberry Pi (python-periphery)
from periphery import I2C
nCard = notecard.OpenI2C(I2C("/dev/i2c-1"), 0, 0)  # 0, 0: address 0x17, default transfer size

# I2C on CircuitPython
# import board, busio
# nCard = notecard.OpenI2C(busio.I2C(board.SCL, board.SDA), 0, 0)

# Serial: Notecard's main UART, fixed at 9600 (pyserial)
# import serial
# nCard = notecard.OpenSerial(serial.Serial("/dev/serial0", 9600))  # macOS: "/dev/tty.usbmodemNOTE1", Windows: "COM4"

# Serial on a Notecarrier Pi: Notecard's AUX port, at 115200 (SERIAL TXRX switch ON)
# nCard = notecard.OpenSerial(serial.Serial("/dev/ttyAMA0", 115200))  # Raspberry Pi 4 and earlier: "/dev/serial0"
```

Pass `debug=True` to either call to print the JSON traffic. On MicroPython and
CircuitPython the port is `machine.I2C`/`machine.UART` or
`busio.I2C`/`busio.UART`; see the
[examples](https://github.com/blues/note-python/tree/main/examples/notecard-basics).

## Requests and commands

- A `req` is a dict with a `"req"` key. Notecard always answers it.
  `nCard.Transaction(req)` sends it and returns the reply as a dict.
- A `cmd` is a dict with a `"cmd"` key. Notecard sends no reply, by design, so
  nothing reports whether it took effect. `nCard.Transaction(cmd)` returns
  `None`; `nCard.Command(cmd)` does the same and raises if the dict has no
  `"cmd"` key. Use a `cmd` only when no one needs the result.
- Notecard errors arrive in the reply's `"err"` field, not as exceptions. Check
  `rsp.get("err")` on every reply. `Transaction` raises an exception when the
  request can't be sent or read: a dict with neither `"req"` nor `"cmd"`, a
  value that isn't JSON-serializable (`TypeError`), a transport failure after
  its retries, or a `{bad-bin}` error from a binary transfer.
- Optional helper modules build requests for you: `from notecard import card,
  hub, note`, then `hub.set(nCard, product=UID, mode="periodic")`. Pass the
  Notecard object first and everything else by keyword. Names are camelCase
  (`card.locationMode`), and Python keywords take a trailing underscore
  (`hub.sync(nCard, in_=True)`). Not every request has a helper; see
  [API.md](https://github.com/blues/note-python/blob/main/API.md). Don't name
  the Notecard object `card`, which shadows the module.

## Common calls

Point Notecard at a Notehub project and set how often it syncs (`hub.set`):

```python
PRODUCT_UID = ""  # ask the user for their Notehub project's ProductUID

req = {"req": "hub.set"}
req["product"] = PRODUCT_UID
req["mode"] = "periodic"
req["outbound"] = 60  # minutes between uploads
rsp = nCard.Transaction(req)
if "err" in rsp:
    print(rsp["err"])
```

Data sent to/from Notecard and Notehub are sent in the form of Notes (JSON
events queued in a Notefile and synced between Notecard and Notehub). First
define the Notefile with a template (`note.template`), once at startup. Its body
gives each field's type with an example value: `14.1` for a 4-byte float, `14`
for a 4-byte integer, `true` for a boolean and `"-"` for a string; see
[Working with Note Templates](https://dev.blues.io/notecard/notecard-walkthrough/low-bandwidth-design.md#working-with-note-templates).
Templated Notes take less memory and data, and a Notefile without a template
holds at most 100 unsynced Notes.

```python
req = {"req": "note.template"}
req["file"] = "sensors.qo"
req["body"] = {"temp": 14.1}  # 4-byte float
rsp = nCard.Transaction(req)
if "err" in rsp:
    print(rsp["err"])
```

Then add each Note (`note.add`), with a body that matches the template:

```python
req = {"req": "note.add"}
req["file"] = "sensors.qo"
req["body"] = {"temp": 21.5}
rsp = nCard.Transaction(req)
if "err" in rsp:
    print(rsp["err"])
```

Read a value from a reply (`card.temp`):

```python
rsp = nCard.Transaction({"req": "card.temp"})
if "err" not in rsp:
    celsius = rsp["value"]
```

## Don't

- Don't invent requests, arguments or response fields. If `api_docs` or the
  Notecard API reference doesn't list a name, it doesn't exist.
- Don't make up a ProductUID or repeat one through the code. Define
  `PRODUCT_UID` once and ask the user for the value.
- Don't add `"sync": true` to every Note outside a demo. Each one requests an
  immediate sync; let `hub.set` set the upload interval.
- Don't use `env.set`; it is deprecated. Set environment variables in Notehub,
  or use `env.default` for a default value.
- Don't expect a reply from a `cmd`, and don't send `"req"` to `Command()`.

## Notecard API

Notecard requests change with Notecard firmware. Look up each one you use:

- Blues Expert MCP, `https://mcp.blues.io/expert/mcp` (no sign-in): read a
  request's arguments with `api_docs`, and check every request you write with
  `api_validate` before you put it in code.
- [Notecard API reference](https://dev.blues.io/api-reference/notecard-api.md),
  with one page per category, such as `card`, `hub` and `note`.

## Docs and tools

- Library guide: <https://dev.blues.io/tools-and-sdks/firmware-libraries/python-library.md>.
  Any dev.blues.io page has a markdown twin: append `.md` to its URL.
- Where sources disagree, the `notecard` package decides this library's Python
  API and the Notecard API reference decides request names and arguments.

## Working on this repository

Only when changing this library's own source, tests or CI:

- Follow [CONTRIBUTING.md](https://github.com/blues/note-python/blob/main/CONTRIBUTING.md).
  Run `make test` and `make precommit` before opening a pull request.
- The helper modules (`card.py`, `dfu.py`, `env.py`, `file.py`, `hub.py`,
  `note.py`, `ntn.py`, `var.py`, `web.py`) are generated from the Notecard API
  schema by `scripts/generate_apis.py`. Change the generator, not those files.
