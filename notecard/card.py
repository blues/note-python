"""card Fluent API Helper."""

##
# @file card.py
#
# @brief card Fluent API Helper.
#
# @section description Description
# This module contains helper methods for calling card.* Notecard API commands.
# This module is optional and not required for use with the Notecard.

from notecard.validators import validate_card_object


@validate_card_object
def attn(card, files=None, mode=None, off=None, on=None, payload=None, seconds=None, start=None, verify=None):
    """Configure hardware notifications from a Notecard to a host MCU. NOTE: Requires a connection between the Notecard ATTN pin and a GPIO pin on the host MCU.

    Args:
        card (Notecard): The current Notecard object.
        files (list): A list of Notefiles to watch for file-based interrupts. Pass an empty array to watch all Notefiles.
        mode (str): A comma-separated list of one or more of the following keywords. Some keywords are only supported on certain types of Notecards.
        off (bool): When `true`, completely disables ATTN processing and sets the pin OFF. This setting is retained across device restarts.
        on (bool): When `true`, enables ATTN processing. This setting is retained across device restarts.
        payload (str): When using `sleep` mode, a payload of data from the host that the Notecard should hold in memory until retrieved by the host.
        seconds (int): To set an ATTN timeout when arming, or when using `sleep`. NOTE: When the Notecard is in `continuous` mode, the `seconds` timeout is serviced by a routine that wakes every 15 seconds. You can predict when the device will wake, by rounding up to the nearest 15 second interval.
        start (bool): When using `sleep` mode and the host has reawakened, request the Notecard to return the stored `payload`.
        verify (bool): When `true`, returns the current attention mode configuration, if any.

    Returns:
        dict: The result of the Notecard request.
    """
    req = {"req": "card.attn"}
    if files:
        req["files"] = files
    if mode:
        req["mode"] = mode
    if off is not None:
        req["off"] = off
    if on is not None:
        req["on"] = on
    if payload:
        req["payload"] = payload
    if seconds is not None:
        req["seconds"] = seconds
    if start is not None:
        req["start"] = start
    if verify is not None:
        req["verify"] = verify
    return card.Transaction(req)


@validate_card_object
def aux(card, connected=None, count=None, file=None, gps=None, limit=None, max=None, mode=None, ms=None, offset=None, rate=None, seconds=None, sensitivity=None, start=None, sync=None, usage=None):
    """Configure various uses of the general-purpose I/O (GPIO) pins `AUX1`-`AUX4` on the Notecard edge connector for tracking applications and simple GPIO sensing and counting tasks.

    Args:
        card (Notecard): The current Notecard object.
        connected (bool): If `true`, defers the sync of the state change Notefile to the next sync as configured by the `hub.set` request.
        count (int): When used with `"mode":"neo-monitor"` or `"mode":"track-neo-monitor"`, this controls the number of NeoPixels to use in a strip. Possible values are `1`, `2`, or `5`.
        file (str): The name of the Notefile used to report state changes when used in conjunction with `"sync": true`. Default Notefile name is `_button.qo`.
        gps (bool): If `true`, along with `"mode":"track"` the Notecard supports the use of an external GPS module. This argument is deprecated. Use the `card.aux.serial` request with a `mode` of `"gps"` instead.
        limit (bool): If `true`, along with `"mode":"track"` and `gps:true` the Notecard will disable concurrent modem use during GPS tracking.
        max (int): When in `gpio` mode, if an `AUX` pin is configured as a `count` type, the maximum number of `seconds`-long sample buckets to collect. Once `max` buckets have been filled, additional counts roll into the final bucket. Passing `0` or omitting this value will provide a single incrementing count of rising edges on the pin.
        mode (str): The AUX mode. If specified, must be one of the following keywords. Some keywords are only supported on certain types of Notecards.
        ms (int): When in `gpio` mode, this argument configures a debouncing interval. With a debouncing interval in place, the Notecard excludes all transitions with a shorter duration than the provided debounce time, in milliseconds. This interval only applies to GPIOs configured with a `usage` of `count`, `count-pulldown`, or `count-pullup`.
        offset (int): When used with `"mode":"neo-monitor"` or `"mode":"track-neo-monitor"`, this is the 1-based index in a strip of NeoPixels that determines which single NeoPixel the host can command.
        rate (int): The AUX UART baud rate for debug communication over the AUXRX and AUXTX pins.
        seconds (int): When in `gpio` mode, if an `AUX` pin is configured as a `count` type, the count of rising edges can be broken into samples of this duration. Passing `0` or omitting this field will total into a single sample.
        sensitivity (int): When used with `"mode":"neo-monitor"` or `"mode":"track-neo-monitor"`, this controls the brightness of NeoPixel lights, where `100` is the maximum brightness and `1` is the minimum.
        start (bool): When in `gpio` mode, if an `AUX` pin is configured as a `count` type, set to `true` to reset counters and start incrementing.
        sync (bool): If `true`, for pins set as `input` by `usage`, the Notecard will autonomously report any state changes as new notes in `file`. For pins used as `count`, the Notecard will use an interrupt to count pulses and will report the total in a new note in `file` unless it has been noted in the previous second.
        usage (list): An ordered list of pin modes for each AUX pin when in GPIO mode.

    Returns:
        dict: The result of the Notecard request.
    """
    req = {"req": "card.aux"}
    if connected is not None:
        req["connected"] = connected
    if count is not None:
        req["count"] = count
    if file:
        req["file"] = file
    if gps is not None:
        req["gps"] = gps
    if limit is not None:
        req["limit"] = limit
    if max is not None:
        req["max"] = max
    if mode:
        req["mode"] = mode
    if ms is not None:
        req["ms"] = ms
    if offset is not None:
        req["offset"] = offset
    if rate is not None:
        req["rate"] = rate
    if seconds is not None:
        req["seconds"] = seconds
    if sensitivity is not None:
        req["sensitivity"] = sensitivity
    if start is not None:
        req["start"] = start
    if sync is not None:
        req["sync"] = sync
    if usage:
        req["usage"] = usage
    return card.Transaction(req)


@validate_card_object
def auxSerial(card, duration=None, limit=None, max=None, minutes=None, mode=None, ms=None, rate=None):
    """Configure various uses of the AUXTX and AUXRX pins on the Notecard's edge connector.

    Args:
        card (Notecard): The current Notecard object.
        duration (int): If using `"mode": "notify,accel"`, specify a sampling duration (in milliseconds) for the Notecard accelerometer.
        limit (bool): If `true`, along with `"mode":"gps"` the Notecard will disable concurrent modem use during GPS tracking.
        max (int): The maximum amount of data, in bytes, that can be sent in a single transmission before the Notecard pauses to allow the host to process incoming data. This value should be set to the size of the host's serial receive buffer minus `1`, which represents the number of bytes the host can absorb before the sender must delay due to the absence of flow control. For example, `note-arduino` uses a buffer size of `(SERIAL_RX_BUFFER_SIZE - 1)`.
        minutes (int): When using `"mode": "notify,dfu"`, specify an interval for notifying the host.
        mode (str): The AUX mode. Must be one of the following:
        ms (int): The delay in milliseconds before sending a buffer of `max` size.
        rate (int): The baud rate or speed at which information is transmitted over AUX serial. The default is `115200` unless using GPS, in which case the default is `9600`.

    Returns:
        dict: The result of the Notecard request.
    """
    req = {"req": "card.aux.serial"}
    if duration is not None:
        req["duration"] = duration
    if limit is not None:
        req["limit"] = limit
    if max is not None:
        req["max"] = max
    if minutes is not None:
        req["minutes"] = minutes
    if mode:
        req["mode"] = mode
    if ms is not None:
        req["ms"] = ms
    if rate is not None:
        req["rate"] = rate
    return card.Transaction(req)


@validate_card_object
def binaryGet(card, cobs=None, length=None, offset=None):
    """Return binary data stored in the binary storage area of the Notecard. The response to this API command first returns the JSON-formatted response object, then the binary data. See the guide on Sending and Receiving Large Binary Objects for best practices when using `card.binary`.

    Args:
        card (Notecard): The current Notecard object.
        cobs (int): The size of the COBS-encoded data you are expecting to be returned (in bytes).
        length (int): Used along with `offset`, the number of bytes to retrieve from the binary storage area of the Notecard.
        offset (int): Used along with `length`, the number of bytes to offset the binary payload from 0 when retrieving binary data from the binary storage area of the Notecard. Primarily used when retrieving multiple fragments of a binary payload from the Notecard.

    Returns:
        dict: The result of the Notecard request.
    """
    req = {"req": "card.binary.get"}
    if cobs is not None:
        req["cobs"] = cobs
    if length is not None:
        req["length"] = length
    if offset is not None:
        req["offset"] = offset
    return card.Transaction(req)


@validate_card_object
def binaryPut(card, cobs=None, offset=None, status=None):
    """Add binary data to the binary storage area of the Notecard. The Notecard expects to receive binary data immediately following the usage of this API command. See the guide on Sending and Receiving Large Binary Objects for best practices when using `card.binary`.

    Args:
        card (Notecard): The current Notecard object.
        cobs (int): The size of the COBS-encoded data (in bytes).
        offset (int): The number of bytes to offset the binary payload from 0 when appending the binary data to the binary storage area of the Notecard. Primarily used when sending multiple fragments of one binary payload to the Notecard.
        status (str): The MD5 checksum of the data, before it has been encoded.

    Returns:
        dict: The result of the Notecard request.
    """
    req = {"req": "card.binary.put"}
    if cobs is not None:
        req["cobs"] = cobs
    if offset is not None:
        req["offset"] = offset
    if status:
        req["status"] = status
    return card.Transaction(req)


@validate_card_object
def binary(card, delete=None):
    """View the status of the binary storage area of the Notecard and optionally clear any data and related `card.binary` variables. See the guide on Sending and Receiving Large Binary Objects for best practices when using `card.binary`.

    Args:
        card (Notecard): The current Notecard object.
        delete (bool): Clear the COBS area on the Notecard and reset all related arguments previously set by a card.binary request.

    Returns:
        dict: The result of the Notecard request.
    """
    req = {"req": "card.binary"}
    if delete is not None:
        req["delete"] = delete
    return card.Transaction(req)


@validate_card_object
def carrier(card, mode=None, set=None):
    """Use the `AUX_CHARGING` pin on the Notecard edge connector to notify the Notecard that the pin is connected to a Notecarrier that supports charging, using open-drain. Once set, `{"charging":true}` will appear in a response if the Notecarrier is currently indicating that charging is in progress.

    Args:
        card (Notecard): The current Notecard object.
        mode (str): The `AUX_CHARGING` mode.
        set (bool): Set to `true`, along with `"mode":"charging"`, if your Notecarrier or custom board drives `AUX_CHARGING` `HIGH` while charging. By default, Notecard expects the pin to be pulled `LOW` while charging. A `"mode":"charging"` request without `set` restores the default.

    Returns:
        dict: The result of the Notecard request.
    """
    req = {"req": "card.carrier"}
    if mode:
        req["mode"] = mode
    if set is not None:
        req["set"] = set
    return card.Transaction(req)


@validate_card_object
def contact(card, email=None, name=None, org=None, role=None):
    """Use to set or retrieve information about the Notecard maintainer. Once set, this information is synced to Notehub.

    Args:
        card (Notecard): The current Notecard object.
        email (str): Set the email address of the Notecard maintainer.
        name (str): Set the name of the Notecard maintainer.
        org (str): Set the organization name of the Notecard maintainer.
        role (str): Set the role of the Notecard maintainer.

    Returns:
        dict: The result of the Notecard request.
    """
    req = {"req": "card.contact"}
    if email:
        req["email"] = email
    if name:
        req["name"] = name
    if org:
        req["org"] = org
    if role:
        req["role"] = role
    return card.Transaction(req)


@validate_card_object
def dfu(card, mode=None, name=None, off=None, on=None, seconds=None, start=None, stop=None):
    """Use to configure a Notecard for Notecard Outboard Firmware Update.

    Args:
        card (Notecard): The current Notecard object.
        mode (str): The `mode` argument allows you to control whether a Notecard's `AUX` pins (default) or `ALT_DFU` pins are used for Notecard Outboard Firmware Update. This argument is only supported on Notecards that have `ALT_DFU` pins, which includes all versions of Notecard Cell+WiFi, non-legacy versions of Notecard Cellular, and Notecard WiFi v2.
        name (str): One of the supported classes of host MCU. Supported MCU classes are `"esp32"`, `"stm32"`, `"stm32-bi"`, `"mcuboot"` (added in v5.3.1), and `"-"`, which resets the configuration. The "bi" in `"stm32-bi"` stands for "boot inverted", and the `"stm32-bi"` option should be used on STM32 family boards where the hardware boot pin is assumed to be active low, instead of active high. Supported MCUs can be found on the Notecarrier F datasheet.
        off (bool): Set to `true` to disable Notecard Outboard Firmware Update from occurring.
        on (bool): Set to `true` to enable Notecard Outboard Firmware Update.
        seconds (int): When used with `"off":true`, disable Notecard Outboard Firmware Update operations for the specified number of `seconds`.
        start (bool): Set to `true` to enable the host RESET if previously disabled with `"stop":true`.
        stop (bool): Set to `true` to disable the host RESET that is normally performed on the host MCU when the Notecard starts up (in order to ensure a clean startup), and also when the Notecard wakes up the host MCU after the expiration of a `card.attn` "sleep" operation. If `true`, the host MCU will not be reset in these two conditions.

    Returns:
        dict: The result of the Notecard request.
    """
    req = {"req": "card.dfu"}
    if mode:
        req["mode"] = mode
    if name:
        req["name"] = name
    if off is not None:
        req["off"] = off
    if on is not None:
        req["on"] = on
    if seconds is not None:
        req["seconds"] = seconds
    if start is not None:
        req["start"] = start
    if stop is not None:
        req["stop"] = stop
    return card.Transaction(req)


@validate_card_object
def hibernate(card, charging=None, reset=None, seconds=None, set=None, usb=None, voff=None, von=None):
    """Puts Notecard into hibernation, a minimum-power state that preserves the battery. While hibernating, Notecard keeps its modem off, doesn't sync, pauses GPS, motion, button, and logging activity, and holds its `ATTN` pin `LOW` so that a host powered through `ATTN` is off too. You can use it in one of two ways: - Manual: use `set` to hibernate now, and `reset` to stop. Manual hibernation ends if Notecard restarts. - Automatic: use `voff` and `von` to hibernate based on battery voltage. Notecard saves these settings, so they survive a restart. Notecard returns an error if you combine the two. Send the request with no arguments to read the current state. Notecard adds a Note to `_power.qo` each time it starts or stops hibernating.

    Args:
        card (Notecard): The current Notecard object.
        charging (bool): When `set` is `true`, stop hibernating when the battery starts charging. Requires a `card.carrier` request with `"mode":"charging"`. Without it, Notecard can't detect charging.
        reset (bool): Set to `true` to stop manual hibernation.
        seconds (int): When using `voff`, how often Notecard checks the battery voltage, in seconds. Notecard wakes for each check, so a shorter interval uses more power. Notecard also checks whenever USB power or charging starts or stops. Set to `-1` to restore the default value.
        set (bool): Set to `true` to hibernate now. Notecard hibernates until you send `reset`, a condition you chose with `usb` or `charging` is met, or Notecard restarts. If a condition you chose is already met, Notecard doesn't hibernate, and the `status` field of the response says why.
        usb (bool): When `set` is `true`, stop hibernating when USB power is connected.
        voff (float): The battery voltage below which Notecard hibernates automatically. Requires a `von` that is higher than `voff`. Set to `-1` to turn off automatic hibernation and clear `von`.
        von (float): The battery voltage at or above which Notecard stops hibernating automatically. Requires `voff`. A gap between the two values keeps a battery that recovers slightly while Notecard hibernates from waking it too soon.

    Returns:
        dict: The result of the Notecard request.
    """
    req = {"req": "card.hibernate"}
    if charging is not None:
        req["charging"] = charging
    if reset is not None:
        req["reset"] = reset
    if seconds is not None:
        req["seconds"] = seconds
    if set is not None:
        req["set"] = set
    if usb is not None:
        req["usb"] = usb
    if voff is not None:
        req["voff"] = voff
    if von is not None:
        req["von"] = von
    return card.Transaction(req)


@validate_card_object
def illumination(card):
    """Use request returns an illumination reading (in lux) from an OPT3001 ambient light sensor connected to Notecard's I2C bus. If no OPT3001 sensor is detected, this request returns an “illumination sensor is not available” error.

    Args:
        card (Notecard): The current Notecard object.

    Returns:
        dict: The result of the Notecard request.
    """
    req = {"req": "card.illumination"}
    return card.Transaction(req)


@validate_card_object
def io(card, i2c=None, mode=None):
    """Can be used to override the Notecard's I2C address from its default of `0x17` and change behaviors of the onboard LED and USB port.

    Args:
        card (Notecard): The current Notecard object.
        i2c (int): The alternate address to use for I2C communication.
        mode (str): Used to control the Notecard's IO behavior, including USB port, LED, I2C master, NTN fallback.

    Returns:
        dict: The result of the Notecard request.
    """
    req = {"req": "card.io"}
    if i2c is not None:
        req["i2c"] = i2c
    if mode:
        req["mode"] = mode
    return card.Transaction(req)


@validate_card_object
def led(card, mode=None, off=None, on=None):
    """Use along with the card.aux API to turn connected LEDs on/off, to enable a specific color on an RGB LED, or to manage a single connected NeoPixel. Monochromatic LEDs must be wired according to the instructions provided in the guide on Using Monitor Mode. Please note that the use of monochromatic LEDs is not supported by Notecard for LoRa. RGB LEDs must be wired according to the instructions provided in the guide on Using RGB-Monitor Mode. Please note that the use of RGB LEDs is not supported by Notecard for LoRa. NeoPixels must be wired according to the instructions provided in the guide on Using Neo-Monitor Mode.

    Args:
        card (Notecard): The current Notecard object.
        mode (str): Used to specify the color of the LED to turn on or off. Note: Notecard for LoRa does not support monochromatic LED or RGB modes, only NeoPixels.
        off (bool): Set to `true` to turn the specified LED or NeoPixel off.
        on (bool): Set to `true` to turn the specified LED or NeoPixel on.

    Returns:
        dict: The result of the Notecard request.
    """
    req = {"req": "card.led"}
    if mode:
        req["mode"] = mode
    if off is not None:
        req["off"] = off
    if on is not None:
        req["on"] = on
    return card.Transaction(req)


@validate_card_object
def locationMode(card, delete=None, lat=None, lon=None, max=None, minutes=None, mode=None, seconds=None, threshold=None, vseconds=None):
    """Set location-related configuration settings. Retrieves the current location mode when passed with no argument.

    Args:
        card (Notecard): The current Notecard object.
        delete (bool): Set to `true` to delete the last known location stored in the Notecard.
        lat (float): When in periodic or continuous mode, providing this value enables ringfencing. The value you provide for this argument should be the latitude of the center of the ringfence, in degrees. When in fixed mode, the value you provide for this argument should be the latitude location of the device itself, in degrees.
        lon (float): When in periodic or continuous mode, providing this value enables ringfencing. The value you provide for this argument should be the longitude of the center of the ringfence, in degrees. When in fixed mode, the value you provide for this argument should be the longitude location of the device itself, in degrees.
        max (int): Meters from a ringfence center. Used to enable ringfence location tracking. If `lat` and `lon` are omitted, the ringfence is centered on the Notecard's current location. Use a value larger than `15`, because Notecard only reports a crossing once a GPS fix is 15 meters past the boundary.
        minutes (int): When ringfence is enabled, the minimum number of minutes between the immediate syncs that ringfence crossings trigger. Notecard adds a Note to `_track.qo` for every crossing, but if another crossing triggered a sync within this many minutes, the new Note waits for the next scheduled sync. This limit has no effect if you set `"sync":true` in a `card.location.track` request, which syncs every tracking Note immediately. On firmware versions before v11.5.1, this is a debounce period instead: after it reports a crossing, Notecard ignores further crossings for this many minutes.
        mode (str): Sets the location mode.
        seconds (int): When in `periodic` mode, location will be sampled at this interval, if the Notecard detects motion. If seconds is < 300, during periods of sustained movement the Notecard will leave its onboard GPS/GNSS on continuously to avoid powering the module on and off repeatedly.
        threshold (int): When in `periodic` mode, the number of motion events (registered by the built-in accelerometer) required to trigger GPS to turn on.
        vseconds (str): In `periodic` mode, overrides `seconds` with a voltage-variable value.

    Returns:
        dict: The result of the Notecard request.
    """
    req = {"req": "card.location.mode"}
    if delete is not None:
        req["delete"] = delete
    if lat is not None:
        req["lat"] = lat
    if lon is not None:
        req["lon"] = lon
    if max is not None:
        req["max"] = max
    if minutes is not None:
        req["minutes"] = minutes
    if mode:
        req["mode"] = mode
    if seconds is not None:
        req["seconds"] = seconds
    if threshold is not None:
        req["threshold"] = threshold
    if vseconds:
        req["vseconds"] = vseconds
    return card.Transaction(req)


@validate_card_object
def location(card):
    """Retrieve the last known location of the Notecard and the time at which it was acquired. Use card.location.mode to configure location settings. This request will return the cell tower location or triangulated location of the most recent session if a GPS/GNSS location is not available. On Notecard for LoRa this request can only return a location set through the card.location.mode request's `"fixed"` mode.

    Args:
        card (Notecard): The current Notecard object.

    Returns:
        dict: The result of the Notecard request.
    """
    req = {"req": "card.location"}
    return card.Transaction(req)


@validate_card_object
def locationTrack(card, alert=None, file=None, heartbeat=None, hours=None, payload=None, start=None, stop=None, sync=None):
    """Store location data in a Notefile at the `periodic` interval, or using a specified `heartbeat`. As of v11.5.1, Notecard stores GPS/GNSS fixes only while the device is on a journey, which starts once GPS/GNSS confirms that the device moved. See How Journeys Start and End. This request is only available when the `card.location.mode` request has been set to `periodic`—e.g. `{"req":"card.location.mode","mode":"periodic","seconds":300}`. If you want to track and transmit data simultaneously consider using an external GPS/GNSS module with the Notecard. If you connect a BME280 sensor on the I2C bus, Notecard will include a temperature, humidity, and pressure reading with each captured Note. If you connect an ENS210 sensor on the I2C bus, Notecard will include a temperature and humidity reading with each captured Note. Learn more in _track.qo.

    Args:
        card (Notecard): The current Notecard object.
        alert (bool): When `start` is `true`, set to `true` to perform an immediate sync to Notehub when a journey starts and when it ends. A journey starts once GPS confirms that the device moved. Unlike `sync`, this doesn't trigger an immediate sync for each tracking Note added while the journey is in progress. Those Notes wait for the next sync, such as the one when the journey ends.
        file (str): The Notefile in which to store tracked location data. See the `_track.qo` Notefile's documentation for details on the format of the data captured.
        heartbeat (bool): When `start` is `true`, set to `true` to capture a tracking Note on a fixed interval even when no motion has been detected. The interval is configured with the `hours` field below. A heartbeat Note records the Notecard's last-known location without activating GPS to obtain a new fix.
        hours (int): When `heartbeat` is `true`, the interval at which to capture a heartbeat tracking Note. A positive value sets the interval in hours (e.g. `2` captures a Note every two hours). To configure an interval shorter than one hour, pass a negative integer whose absolute value is the number of minutes (e.g. `-30` captures a Note every 30 minutes).
        payload (str): A base64-encoded binary payload to attach to the next `_track.qo` Note of the current journey. Notecard ignores it unless tracking is on and a journey is in progress, and discards it if the journey ends before that Note is added. See the guide on Sampling at Predefined Intervals for more details.
        start (bool): Set to `true` to start Notefile tracking.
        stop (bool): Set to `true` to stop Notefile tracking.
        sync (bool): Set to `true` to perform an immediate sync to the Notehub each time a new Note is added.

    Returns:
        dict: The result of the Notecard request.
    """
    req = {"req": "card.location.track"}
    if alert is not None:
        req["alert"] = alert
    if file:
        req["file"] = file
    if heartbeat is not None:
        req["heartbeat"] = heartbeat
    if hours is not None:
        req["hours"] = hours
    if payload:
        req["payload"] = payload
    if start is not None:
        req["start"] = start
    if stop is not None:
        req["stop"] = stop
    if sync is not None:
        req["sync"] = sync
    return card.Transaction(req)


@validate_card_object
def monitor(card, count=None, mode=None, off=None, on=None, usb=None):
    """When a Notecard is in monitor mode, this API is used to configure the general-purpose `AUX1`-`AUX4` pins to test and monitor Notecard activity.

    Args:
        card (Notecard): The current Notecard object.
        count (int): The number of pulses to send to the overridden AUX pin LED. To return the LED to its default behavior, use `"off": true` along with the `mode` of the LED.
        mode (str): Can be set to one of `green`, `red` or `yellow` to temporarily override the behavior of an AUX pin LED. See Using Monitor Mode for additional details.
        off (bool): Set to `true`, along with a `mode`, to clear an override and return that AUX pin LED to its default behavior.
        on (bool): Set to `true`, along with a `mode`, to turn that AUX pin LED on continuously.
        usb (bool): Set to `true` to configure LED behavior so that it is only active when the Notecard is connected to USB power.

    Returns:
        dict: The result of the Notecard request.
    """
    req = {"req": "card.monitor"}
    if count is not None:
        req["count"] = count
    if mode:
        req["mode"] = mode
    if off is not None:
        req["off"] = off
    if on is not None:
        req["on"] = on
    if usb is not None:
        req["usb"] = usb
    return card.Transaction(req)


@validate_card_object
def motionMode(card, motion=None, seconds=None, sensitivity=None, start=None, stop=None):
    """Configure accelerometer motion monitoring parameters used when providing results to `card.motion`.

    Args:
        card (Notecard): The current Notecard object.
        motion (int): If `motion` is > 0, a card.motion request will return a `"mode"` of `"moving"` or `"stopped"`. The `motion` value is the threshold for how many motion events in a single bucket will trigger a motion status change. Learn how to configure this feature in this guide.
        seconds (int): Period for each bucket of movements to be accumulated when `minutes` is used with `card.motion`.
        sensitivity (int): Used to set the accelerometer sample rate. The default sample rate of 1.6Hz could miss short-duration accelerations (e.g. bumps and jolts), and free fall detection may not work reliably with short falls. The penalty for increasing the sample rate to 25Hz is increased current consumption by ~1.5uA relative to the default `-1` setting.
        start (bool): `true` to enable the Notecard accelerometer and start motion tracking.
        stop (bool): `true` to disable the Notecard accelerometer and stop motion tracking.

    Returns:
        dict: The result of the Notecard request.
    """
    req = {"req": "card.motion.mode"}
    if motion is not None:
        req["motion"] = motion
    if seconds is not None:
        req["seconds"] = seconds
    if sensitivity is not None:
        req["sensitivity"] = sensitivity
    if start is not None:
        req["start"] = start
    if stop is not None:
        req["stop"] = stop
    return card.Transaction(req)


@validate_card_object
def motion(card, minutes=None):
    """Return information about the Notecard accelerometer's motion and orientation. Motion tracking must be enabled first with `card.motion.mode`. Otherwise, this request will return `{}`.

    Args:
        card (Notecard): The current Notecard object.
        minutes (int): Amount of time to sample for buckets of accelerometer-measured movement. For instance, `5` will sample motion events for the previous five minutes and return a `movements` string with motion counts in each bucket.

    Returns:
        dict: The result of the Notecard request.
    """
    req = {"req": "card.motion"}
    if minutes is not None:
        req["minutes"] = minutes
    return card.Transaction(req)


@validate_card_object
def motionSync(card, count=None, minutes=None, start=None, stop=None, threshold=None):
    """Configure automatic sync triggered by Notecard movement.

    Args:
        card (Notecard): The current Notecard object.
        count (int): The number of most recent motion buckets to examine.
        minutes (int): The maximum frequency at which sync will be triggered. Even if a `threshold` is set and exceeded, there will only be a single sync for this amount of time.
        start (bool): `true` to start motion-triggered syncing.
        stop (bool): `true` to stop motion-triggered syncing.
        threshold (int): The number of buckets that must indicate motion in order to trigger a sync. If set to `0`, the Notecard will only perform a sync when its orientation changes.

    Returns:
        dict: The result of the Notecard request.
    """
    req = {"req": "card.motion.sync"}
    if count is not None:
        req["count"] = count
    if minutes is not None:
        req["minutes"] = minutes
    if start is not None:
        req["start"] = start
    if stop is not None:
        req["stop"] = stop
    if threshold is not None:
        req["threshold"] = threshold
    return card.Transaction(req)


@validate_card_object
def motionTrack(card, count=None, file=None, minutes=None, now=None, start=None, stop=None, threshold=None):
    """Configure automatic capture of Notecard accelerometer motion in a Notefile.

    Args:
        card (Notecard): The current Notecard object.
        count (int): The number of most recent motion buckets to examine.
        file (str): The Notefile to use for motion capture Notes. See the `_motion.qo` Notefile's documentation for details on the format of the data captured.
        minutes (int): The maximum period to capture Notes in the Notefile.
        now (bool): Set to `true` to trigger the immediate creation of a `_motion.qo` event if the orientation of the Notecard changes (overriding the `minutes` setting).
        start (bool): `true` to start motion capture.
        stop (bool): `true` to stop motion capture.
        threshold (int): The number of buckets that must indicate motion in order to capture.

    Returns:
        dict: The result of the Notecard request.
    """
    req = {"req": "card.motion.track"}
    if count is not None:
        req["count"] = count
    if file:
        req["file"] = file
    if minutes is not None:
        req["minutes"] = minutes
    if now is not None:
        req["now"] = now
    if start is not None:
        req["start"] = start
    if stop is not None:
        req["stop"] = stop
    if threshold is not None:
        req["threshold"] = threshold
    return card.Transaction(req)


@validate_card_object
def random(card, count=None, mode=None):
    """Obtain a single random 32 bit unsigned integer modulo or `count` number of bytes of random data from the Notecard hardware random number generator.

    Args:
        card (Notecard): The current Notecard object.
        count (int): If the `mode` argument is excluded from the request, the Notecard uses this as an upper-limit parameter and returns a random unsigned 32 bit integer between zero and the value provided. If `"mode":"payload"` is used, this argument sets the number of random bytes of data to return in a base64-encoded buffer from the Notecard.
        mode (str): Accepts a single value `"payload"` and, if specified, uses the `count` value to determine the number of bytes of random data to generate and return to the host.

    Returns:
        dict: The result of the Notecard request.
    """
    req = {"req": "card.random"}
    if count is not None:
        req["count"] = count
    if mode:
        req["mode"] = mode
    return card.Transaction(req)


@validate_card_object
def power(card, hours=None, minutes=None, reset=None):
    """Use `card.power` API is used to configure a connected Mojo device or to manually request power consumption readings in firmware.

    Args:
        card (Notecard): The current Notecard object.
        hours (int): How often, in hours, Notecard should log power consumption in a `_log.qo` Note. Provided as a convenience alternative to `minutes`. If both `hours` and `minutes` are provided, the resulting cadence is the sum of the two. Notecard only adds these Notes when the `_log` environment variable is `1`, `on`, `all`, or a list that includes `power`, so none are added by default.
        minutes (int): How often, in minutes, Notecard should log power consumption in a `_log.qo` Note. The default value is `720` (12 hours). May be combined with `hours`, in which case the two values are added together. Notecard only adds these Notes when the `_log` environment variable is `1`, `on`, `all`, or a list that includes `power`, so none are added by default.
        reset (bool): Set to `true` to reset the power consumption counters back to 0.

    Returns:
        dict: The result of the Notecard request.
    """
    req = {"req": "card.power"}
    if hours is not None:
        req["hours"] = hours
    if minutes is not None:
        req["minutes"] = minutes
    if reset is not None:
        req["reset"] = reset
    return card.Transaction(req)


@validate_card_object
def powerNotify(card, mode=None, seconds=None, sync=None):
    """Add a Note to `_power.qo` when a power source turns on or off, such as when someone unplugs a device. Send the request with no arguments to read the current settings and which power sources Notecard has confirmed are on.

    Args:
        card (Notecard): The current Notecard object.
        mode (str): The power sources to monitor, as a comma-separated list of one or more of the values below (e.g. `"usb,charging"`). Each request with a `mode` replaces the previous list.
        seconds (int): How long a power source must stay on or off, in seconds, before Notecard adds a Note. This keeps a loose connector or a charger that cycles on and off from adding many Notes. Whatever value you set, a power source must also have been in its previous state for at least two minutes. Set to `-1` to restore the default value.
        sync (bool): Set to `true` to sync immediately when Notecard adds a Note for a power source that turned on or off. Notecard only reads `sync` when the request also has a `mode`, and a request with a `mode` but no `sync` turns immediate syncing off.

    Returns:
        dict: The result of the Notecard request.
    """
    req = {"req": "card.power.notify"}
    if mode:
        req["mode"] = mode
    if seconds is not None:
        req["seconds"] = seconds
    if sync is not None:
        req["sync"] = sync
    return card.Transaction(req)


@validate_card_object
def restart(card):
    """Perform a firmware restart of the Notecard.

    Args:
        card (Notecard): The current Notecard object.

    Returns:
        dict: The result of the Notecard request.
    """
    req = {"req": "card.restart"}
    return card.Transaction(req)


@validate_card_object
def sleep(card, mode=None, off=None, on=None, seconds=None):
    """Allow the ESP32-based Notecard WiFi v2 to fall back to a low current draw when idle (this behavior differs from the STM32-based Notecards that have a `STOP` mode where UART and I2C may still operate). Note that this power state is not available if the Notecard is plugged in via USB. Read more in the guide on using Deep Sleep Mode on Notecard WiFi v2.

    Args:
        card (Notecard): The current Notecard object.
        mode (str): Set to `"accel"` to wake from deep sleep on any movement detected by the onboard accelerometer. Set to `"-accel"` to reset to the default setting.
        off (bool): Set to `true` to disable the sleep mode on Notecard.
        on (bool): Set to `true` to enable Notecard to sleep once it is idle for >= 30 seconds.
        seconds (int): The number of seconds the Notecard will wait before entering sleep mode (minimum value is 30).

    Returns:
        dict: The result of the Notecard request.
    """
    req = {"req": "card.sleep"}
    if mode:
        req["mode"] = mode
    if off is not None:
        req["off"] = off
    if on is not None:
        req["on"] = on
    if seconds is not None:
        req["seconds"] = seconds
    return card.Transaction(req)


@validate_card_object
def restore(card, connected=None, delete=None):
    """Perform a factory reset on the Notecard and restarts. Sending this request without either of the optional arguments below will only reset the Notecard's file system, thus forcing a re-sync of all Notefiles from Notehub. On Notecard for LoRa there is no option to retain configuration settings, and providing `"delete": true` is required. The Notecard for LoRa retains LoRaWAN configuration after factory resets.

    Args:
        card (Notecard): The current Notecard object.
        connected (bool): Set to `true` to also reset the device's record on Notehub. The next time the Notecard connects to Notehub with the same `ProductUID` it had when this request was sent, Notehub deletes the device's environment variables, Notefiles, Notefile templates, and fleet memberships, and the device continues in the project as if newly added. This does not remove the device from the project, its events are kept, and it can lift a block placed on the device in Notehub.
        delete (bool): Set to `true` to reset most Notecard configuration settings. Note that this does not reset stored WiFi credentials or the alternate I2C address (if previously set) so the Notecard can still contact the network after a reset. The Notecard will be unable to sync with Notehub until the `ProductUID` is set again.

    Returns:
        dict: The result of the Notecard request.
    """
    req = {"req": "card.restore"}
    if connected is not None:
        req["connected"] = connected
    if delete is not None:
        req["delete"] = delete
    return card.Transaction(req)


@validate_card_object
def status(card):
    """Return general information about the Notecard's operating status.

    Args:
        card (Notecard): The current Notecard object.

    Returns:
        dict: The result of the Notecard request.
    """
    req = {"req": "card.status"}
    return card.Transaction(req)


@validate_card_object
def temp(card, minutes=None, status=None, stop=None, sync=None):
    """Get the current temperature from the Notecard's onboard calibrated temperature sensor.

    Args:
        card (Notecard): The current Notecard object.
        minutes (int): If specified, creates a templated `_temp.qo` Notefile that records the Notecard's temperature at the specified interval in minutes. If the Notecard detects a BME280 or ENS210 sensor on its I2C bus, or a BME280 connected to its AUX pins using card.aux track mode, each Note uses the sensor's temperature instead and includes humidity readings. Notes from BME280 sensors also include pressure readings.
        status (str): Overrides `minutes` with a voltage-variable value. For example: `"usb:15;high:30;normal:60;720"`. See Voltage-Variable Sync Behavior for more information on configuring these values.
        stop (bool): If set to `true`, the Notecard will stop logging the temperature value at the interval specified with the `minutes` parameter (see above).
        sync (bool): If set to `true`, the Notecard will sync each time it adds a `_temp.qo` Note. Send it in the same request as `minutes` or `status` (see above).

    Returns:
        dict: The result of the Notecard request.
    """
    req = {"req": "card.temp"}
    if minutes is not None:
        req["minutes"] = minutes
    if status:
        req["status"] = status
    if stop is not None:
        req["stop"] = stop
    if sync is not None:
        req["sync"] = sync
    return card.Transaction(req)


@validate_card_object
def time(card):
    """Retrieve current date and time information in UTC. Upon power-up, the Notecard must complete a sync to Notehub in order to obtain time and location data. Before the time is obtained, this request will return `{"zone":"UTC,Unknown"}`. The Notecard's stored timezone is only updated when a new Notehub session begins.

    Args:
        card (Notecard): The current Notecard object.

    Returns:
        dict: The result of the Notecard request.
    """
    req = {"req": "card.time"}
    return card.Transaction(req)


@validate_card_object
def trace(card, mode=None):
    """Enable and disable trace mode on a Notecard for debugging.

    Args:
        card (Notecard): The current Notecard object.
        mode (str): The mode parameter.

    Returns:
        dict: The result of the Notecard request.
    """
    req = {"req": "card.trace"}
    if mode:
        req["mode"] = mode
    return card.Transaction(req)


@validate_card_object
def transport(card, allow=None, method=None, seconds=None, set=None, umin=None, uoff=None):
    """Specify the connectivity protocol to prioritize on the Notecard Cell+WiFi, or when using NTN mode with Starnote and a compatible Notecard.

    Args:
        card (Notecard): The current Notecard object.
        allow (bool): Set to `true` to allow adding Notes to templated Notefiles that have no `port` while connected over a non-terrestrial network. See Define NTN vs non-NTN Templates.
        method (str): The connectivity method to enable on the Notecard. See Connection Retry and Fallback Behaviors for when the Notecard falls back to the next transport and when it retries the preferred one. If the new value changes the transport (for example, from `wifi` to `cell`), the Notecard closes any open Notehub session and uses the new transport on its next connection.
        seconds (int): The amount of time (in seconds) a Notecard will spend on any fallback transport before retrying the first transport specified in the `method`. The default is `3600` or 60 minutes.
        set (bool): Set to `true` to apply the `allow` argument without also changing the transport `method`.
        umin (bool): Set to `true` to force a longer network transport timeout when using Wideband Notecards.
        uoff (bool): Set to `true` to turn off the longer network transport timeout set with `umin`.

    Returns:
        dict: The result of the Notecard request.
    """
    req = {"req": "card.transport"}
    if allow is not None:
        req["allow"] = allow
    if method:
        req["method"] = method
    if seconds is not None:
        req["seconds"] = seconds
    if set is not None:
        req["set"] = set
    if umin is not None:
        req["umin"] = umin
    if uoff is not None:
        req["uoff"] = uoff
    return card.Transaction(req)


@validate_card_object
def triangulate(card, minutes=None, mode=None, on=None, set=None, text=None, time=None, usb=None):
    """Enable or disables a behavior by which the Notecard gathers information about surrounding cell towers and/or WiFi access points with each new Notehub session.

    Args:
        card (Notecard): The current Notecard object.
        minutes (int): Minimum delay, in minutes, between triangulation attempts. Use `0` for no time-based suppression.
        mode (str): The triangulation approach to use for determining the Notecard location. The following keywords can be used separately or together in a comma-delimited list, in any order. See Using Cell Tower & WiFi Triangulation for more information.
        on (bool): `true` to instruct the Notecard to triangulate even if the module has not moved. Only takes effect when `set` is `true`.
        set (bool): `true` to instruct the module to use the state of the `on` and `usb` arguments.
        text (str): When using WiFi triangulation, a newline-terminated list of WiFi access points obtained by the external module. Format should follow the ESP32's AT+CWLAP command output.
        time (int): When passed with `text`, records the time that the WiFi access point scan was performed. If not provided, Notecard time is used.
        usb (bool): `true` to use perform triangulation only when the Notecard is connected to USB power. Only takes effect when `set` is `true`.

    Returns:
        dict: The result of the Notecard request.
    """
    req = {"req": "card.triangulate"}
    if minutes is not None:
        req["minutes"] = minutes
    if mode:
        req["mode"] = mode
    if on is not None:
        req["on"] = on
    if set is not None:
        req["set"] = set
    if text:
        req["text"] = text
    if time is not None:
        req["time"] = time
    if usb is not None:
        req["usb"] = usb
    return card.Transaction(req)


@validate_card_object
def usageGet(card, mode=None, offset=None):
    """Return the Notecard's network usage statistics for cellular and WiFi transmissions.

    Args:
        card (Notecard): The current Notecard object.
        mode (str): The time period to use for statistics. Must be one of:
        offset (int): The number of time periods to look backwards, based on the specified `mode`. To accurately determine the start of the calculated time period when using `offset`, use the `time` value of the response. Likewise, to calculate the end of the time period, add the `seconds` value to the `time` value.

    Returns:
        dict: The result of the Notecard request.
    """
    req = {"req": "card.usage.get"}
    if mode:
        req["mode"] = mode
    if offset is not None:
        req["offset"] = offset
    return card.Transaction(req)


@validate_card_object
def usageTest(card, days=None, hours=None, megabytes=None):
    """Calculate a projection of how long the available cellular data quota will last based on the observed usage patterns.

    Args:
        card (Notecard): The current Notecard object.
        days (int): Number of days to use for the test.
        hours (int): If you want to analyze a period shorter than one day, the number of hours to use for the test.
        megabytes (int): The Notecard lifetime cellular data quota (in megabytes) to use for the test.

    Returns:
        dict: The result of the Notecard request.
    """
    req = {"req": "card.usage.test"}
    if days is not None:
        req["days"] = days
    if hours is not None:
        req["hours"] = hours
    if megabytes is not None:
        req["megabytes"] = megabytes
    return card.Transaction(req)


@validate_card_object
def version(card):
    """Return firmware version information for the Notecard.

    Args:
        card (Notecard): The current Notecard object.

    Returns:
        dict: The result of the Notecard request.
    """
    req = {"req": "card.version"}
    return card.Transaction(req)


@validate_card_object
def voltage(card, alert=None, calibration=None, hours=None, mode=None, name=None, now=None, off=None, offset=None, on=None, reset=None, set=None, sync=None, usb=None, vmax=None, vmin=None):
    """Provide the current VMODEM_P voltage level on the Notecard, and provides information about historical voltage trends. When used with the mode argument, configures voltage thresholds based on how the device is powered.

    Args:
        card (Notecard): The current Notecard object.
        alert (bool): When enabled and the `usb` argument is set to `true`, the Notecard adds a Note to the `_health.qo` Notefile whenever USB power is connected or disconnected. The Note's `text` field contains `{usb-enabled}` when USB power is connected and `{usb-disabled}` when disconnected.
        calibration (float): The offset, in volts, to account for the forward voltage drop of the diode used between the battery and Notecard in either Blues- or customer-designed Notecarriers.
        hours (int): The number of hours to analyze, up to 720 (30 days).
        mode (str): Used to set voltage thresholds based on how the Notecard will be powered, and which can be used to configure voltage-variable Notecard behavior. Each value is shorthand that assigns a battery voltage reading to a given device state like `high`, `normal`, `low`, and `dead`. In addition to the named presets below, a custom semicolon-separated shorthand string may be provided using any combination of the `usb`, `high`, `normal`, `low`, and `dead` states (e.g. `"usb:4.6;high:4.2;normal:3.6;low:0"`). NOTE: Setting voltage thresholds is not supported on the Notecard XP.
        name (str): Specifies an environment variable to override application default timing values.
        now (bool): By default, the returned `value` is an average of the voltage readings taken over the previous 15 minutes, which smooths out momentary fluctuations. Set to `true` to return the instantaneous voltage reading instead.
        off (bool): Disable historic voltage trend calculations.
        offset (int): Number of hours to move into the past before starting analysis.
        on (bool): Enable historic voltage trend calculations.
        reset (bool): Set to `true` to clear a calibration value previously set with `set` and `calibration`, restoring the default calibration.
        set (bool): Used along with `calibration`, set to `true` to specify a new calibration value.
        sync (bool): When enabled and the `usb` argument is set to `true`, the Notecard will perform a sync when USB power is connected or disconnected.
        usb (bool): When enabled, the Notecard will monitor for changes to USB power state.
        vmax (float): Ignore voltage readings above this level when performing calculations. Defaults to the maximum voltage the Notecard's components are rated for.
        vmin (float): Ignore voltage readings below this level when performing calculations. Defaults to the minimum voltage the Notecard's components are rated for.

    Returns:
        dict: The result of the Notecard request.
    """
    req = {"req": "card.voltage"}
    if alert is not None:
        req["alert"] = alert
    if calibration is not None:
        req["calibration"] = calibration
    if hours is not None:
        req["hours"] = hours
    if mode:
        req["mode"] = mode
    if name:
        req["name"] = name
    if now is not None:
        req["now"] = now
    if off is not None:
        req["off"] = off
    if offset is not None:
        req["offset"] = offset
    if on is not None:
        req["on"] = on
    if reset is not None:
        req["reset"] = reset
    if set is not None:
        req["set"] = set
    if sync is not None:
        req["sync"] = sync
    if usb is not None:
        req["usb"] = usb
    if vmax is not None:
        req["vmax"] = vmax
    if vmin is not None:
        req["vmin"] = vmin
    return card.Transaction(req)


@validate_card_object
def wirelessPenalty(card, add=None, max=None, min=None, rate=None, reset=None, set=None):
    """View the current state of a Notecard Penalty Box, manually remove the Notecard from a penalty box, or override penalty box defaults.

    Args:
        card (Notecard): The current Notecard object.
        add (int): The number of minutes to add to successive retries. Used with the `set` argument to override the Network Registration Failure Penalty Box defaults.
        max (int): The maximum number of minutes that a device can be in a Network Registration Failure Penalty Box. Used with the `set` argument to override the Network Registration Failure Penalty Box defaults.
        min (int): The number of minutes of the first retry interval of a Network Registration Failure Penalty Box. Used with the `set` argument to override the Network Registration Failure Penalty Box defaults.
        rate (float): The rate at which the penalty box time multiplier is increased over successive retries. Used with the `set` argument to override the Network Registration Failure Penalty Box defaults.
        reset (bool): Set to `true` to remove the Notecard from certain types of penalty boxes.
        set (bool): Set to `true` to override the default settings of the Network Registration Failure Penalty Box.

    Returns:
        dict: The result of the Notecard request.
    """
    req = {"req": "card.wireless.penalty"}
    if add is not None:
        req["add"] = add
    if max is not None:
        req["max"] = max
    if min is not None:
        req["min"] = min
    if rate is not None:
        req["rate"] = rate
    if reset is not None:
        req["reset"] = reset
    if set is not None:
        req["set"] = set
    return card.Transaction(req)


@validate_card_object
def wireless(card, apn=None, hours=None, method=None, mode=None):
    """View the last known network state, or customize the behavior of the modem. Note: Be careful when using this mode with hardware not on hand as a mistake may cause loss of network and Notehub access.

    Args:
        card (Notecard): The current Notecard object.
        apn (str): Access Point Name (APN) when using an external SIM. Use `"-"` to reset to the Notecard default APN.
        hours (int): When using the `method` argument with `"dual-primary-secondary"` or `"dual-secondary-primary"`, this is the number of hours after which the Notecard will attempt to switch back to the preferred SIM.
        method (str): Used when configuring a Notecard to failover to a different SIM.
        mode (str): Network scan mode. Must be one of:

    Returns:
        dict: The result of the Notecard request.
    """
    req = {"req": "card.wireless"}
    if apn:
        req["apn"] = apn
    if hours is not None:
        req["hours"] = hours
    if method:
        req["method"] = method
    if mode:
        req["mode"] = mode
    return card.Transaction(req)


@validate_card_object
def wifi(card, name=None, org=None, password=None, ssid=None, start=None, text=None):
    r"""Set up a Notecard's connection to a WiFi access point.

    Args:
        card (Notecard): The current Notecard object.
        name (str): By default, the Notecard creates a SoftAP (software enabled access point) under the name "Notecard". You can use the `name` argument to change the name of the SoftAP to a custom name. If you include a `-` at the end of the `name` (for example `"name": "acme-"`), the Notecard will append the last four digits of the network's MAC address (for example `acme-025c`). This allows you to distinguish between multiple Notecards in SoftAP mode.
        org (str): If specified, replaces the Blues logo on the SoftAP page with the provided name.
        password (str): The network password of the WiFi access point. Alternatively, use `-` to clear an already set password or to connect to an open access point.
        ssid (str): The SSID of the WiFi access point. Alternatively, use `-` to clear an already set SSID.
        start (bool): Specify `true` to activate SoftAP mode on the Notecard programmatically.
        text (str): A string containing an array of access points the Notecard should attempt to use. The access points should be provided in the following format: `["FIRST-SSID","FIRST-PASSWORD"],["SECOND-SSID","SECOND-PASSWORD"]`. You may need to escape any quotes used in this argument before passing it to the Notecard. For example, the following is a valid request to pass to a Notecard through the In-Browser Terminal. `{"req":"card.wifi", "text":"[\"FIRST-SSID\",\"FIRST-PASSWORD\"]"}`

    Returns:
        dict: The result of the Notecard request.
    """
    req = {"req": "card.wifi"}
    if name:
        req["name"] = name
    if org:
        req["org"] = org
    if password:
        req["password"] = password
    if ssid:
        req["ssid"] = ssid
    if start is not None:
        req["start"] = start
    if text:
        req["text"] = text
    return card.Transaction(req)
