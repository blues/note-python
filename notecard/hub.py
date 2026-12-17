"""hub Fluent API Helper."""

##
# @file hub.py
#
# @brief hub Fluent API Helper.
#
# @section description Description
# This module contains helper methods for calling hub.* Notecard API commands.
# This module is optional and not required for use with the Notecard.

from notecard.validators import validate_card_object


@validate_card_object
def get(card):
    """Retrieve the current Notehub configuration for the Notecard.

    Args:
        card (Notecard): The current Notecard object.

    Returns:
        dict: The result of the Notecard request.
    """
    req = {"req": "hub.get"}
    return card.Transaction(req)


@validate_card_object
def log(card, alert=None, sync=None, text=None):
    """Add a "device health" log message to send to Notehub on the next sync via the healthhost.qo Notefile.

    Args:
        card (Notecard): The current Notecard object.
        alert (bool): `true` if the message is urgent. This doesn't change how the Notecard handles the message. It adds `"alert":true` to the logged Note, so you can act on it after the Note reaches Notehub.
        sync (bool): `true` to sync the log message to Notehub immediately. Setting `true` also removes the Notecard from certain types of penalty boxes.
        text (str): Text to log. If omitted, nothing is logged.

    Returns:
        dict: The result of the Notecard request.
    """
    req = {"req": "hub.log"}
    if alert is not None:
        req["alert"] = alert
    if sync is not None:
        req["sync"] = sync
    if text:
        req["text"] = text
    return card.Transaction(req)


@validate_card_object
def set(card, align=None, details=None, duration=None, host=None, inbound=None, mode=None, off=None, on=None, outbound=None, product=None, seconds=None, sn=None, sync=None, umin=None, uoff=None, uperiodic=None, version=None, vinbound=None, voutbound=None):
    """Use hub.set request is the primary method for controlling the Notecard's Notehub connection and sync behavior.

    Args:
        card (Notecard): The current Notecard object.
        align (bool): Use `true` to align syncs on a regular time-periodic cycle. The cycle is anchored to the moment the Notecard first obtained valid time after booting, not to a wall-clock time.
        details (str): When using Notecard for LoRa you can use this argument to provide information about an alternative LoRaWAN server or service you would like the Notecard to use. The argument you provide must be a JSON object with three keys, "deveui", "appeui", and "appkey", all of which are hexadecimal strings with no leading 0x. For example: `{"deveui":"0080E11500088B37","appeui":"6E6F746563617264","appkey":"00088B3700112233445566778899AABB"}` The LoRaWAN details you send to a Notecard become part of its permanent configuration, and survive factory resets. You can reset a Notecard's LoRaWAN details to its default values by providing a `"-"` for the details argument.
        duration (int): When in `continuous` mode, the amount of time, in minutes, of each session (the minimum allowed value is `15`). When this time elapses, the Notecard gracefully ends the current session and starts a new one in order to sync session-specific data to Notehub.
        host (str): The hostname of the Notehub service, such as `a.notefile.net` (the default). Use `"-"` to reset to the default value.
        inbound (int): The maximum wait time, in minutes, before syncing inbound data from Notehub. The default value of `0` disables automatic inbound syncing, meaning inbound data is only synced when explicitly requested, such as with `hub.sync`. Because of this, the `inbound` argument is required in `periodic` and `continuous` modes. Set to `-1` to restore the default value. The `_sync_inbound_mins` reserved environment variable and its variants override this setting when defined.
        mode (str): The Notecard's synchronization mode. NOTE: The Notecard must be in `periodic`, `continuous`, or `live` mode to use the onboard GPS module.
        off (bool): Set to `true` to manually instruct the Notecard to resume periodic mode after a web transaction has completed.
        on (bool): If in `periodic` mode, used to temporarily switch the Notecard to `continuous` mode, typically to perform a web transaction. The Notecard stays in `continuous` mode until `seconds` pass without a web transaction, or until you send `off`, then returns to `periodic` mode. Ignored if the Notecard is already in `continuous` mode.
        outbound (int): The maximum wait time, in minutes, before syncing outbound data from the Notecard. The default value of `0` disables automatic outbound syncing, meaning outbound data is only synced when explicitly requested, such as with `hub.sync`. Because of this, the `outbound` argument is required in `periodic` and `continuous` modes. Set to `-1` to restore the default value. The `_sync_outbound_mins` reserved environment variable and its variants override this setting when defined.
        product (str): A Notehub-managed unique identifier that is used to match Devices with Projects. This string is used during a device's auto-provisioning to find the Notehub Project that, once provisioned, will securely manage the device and its data.
        seconds (int): If in `periodic` mode and using `on` above, the number of seconds the Notecard waits without a web transaction before switching back to periodic mode. Each web transaction restarts this wait. If not set, a default of 300 seconds is used. Ignored if the Notecard is already in continuous mode.
        sn (str): The end product's serial number.
        sync (bool): If in `continuous` mode, automatically and immediately sync each time an inbound Notefile change is detected on Notehub. This argument is deprecated as of v11.5.1. Use `live` mode instead, which returns an error if you also set `sync` to `true`. On earlier firmware versions, keep using `sync` with `continuous` mode. NOTE: The `sync` argument is not supported when a Notecard is in NTN mode.
        umin (bool): Set to `true` to use USB/line power variable sync behavior, enabling the Notecard to stay in `continuous` mode when connected to USB/line power and fall back to `minimum` mode when disconnected. Must be sent in the same request as `mode`. Any later `hub.set` that sets `mode` without this argument turns it off.
        uoff (bool): Set to `true` to use USB/line power variable sync behavior, enabling the Notecard to stay in `continuous` mode when connected to USB/line power and fall back to `off` mode when disconnected. Must be sent in the same request as `mode`. Any later `hub.set` that sets `mode` without this argument turns it off.
        uperiodic (bool): Set to `true` to use USB/line power variable sync behavior, enabling the Notecard to stay in `continuous` mode when connected to USB/line power and fall back to `periodic` mode when disconnected. Must be sent in the same request as `mode`. Any later `hub.set` that sets `mode` without this argument turns it off.
        version (str): The version of your host firmware. The value provided will appear on your device in Notehub under the "Host Firmware" tab. You may pass a simple version number string (e.g. "1.0.0.0"), or an object with detailed information about the firmware image. If you provide an object it must take the following form. `{"org":"my-organization","product":"My Product","description":"A description of the image","version":"1.2.4","built":"Jan 01 2025 01:02:03","ver_major":1,"ver_minor":2,"ver_patch":4,"ver_build": 5,"builder":"The Builder"}` If your project uses Notecard Outboard Firmware Update, you can alternatively use the `dfu.status` request to set your host firmware version.
        vinbound (str): Overrides `inbound` with a voltage-variable value. Use `"-"` to clear this value. NOTE: Setting voltage-variable values is not supported on Notecard XP.
        voutbound (str): Overrides `outbound` with a voltage-variable value. Use `"-"` to clear this value. NOTE: Setting voltage-variable values is not supported on Notecard XP.

    Returns:
        dict: The result of the Notecard request.
    """
    req = {"req": "hub.set"}
    if align is not None:
        req["align"] = align
    if details:
        req["details"] = details
    if duration is not None:
        req["duration"] = duration
    if host:
        req["host"] = host
    if inbound is not None:
        req["inbound"] = inbound
    if mode:
        req["mode"] = mode
    if off is not None:
        req["off"] = off
    if on is not None:
        req["on"] = on
    if outbound is not None:
        req["outbound"] = outbound
    if product:
        req["product"] = product
    if seconds is not None:
        req["seconds"] = seconds
    if sn:
        req["sn"] = sn
    if sync is not None:
        req["sync"] = sync
    if umin is not None:
        req["umin"] = umin
    if uoff is not None:
        req["uoff"] = uoff
    if uperiodic is not None:
        req["uperiodic"] = uperiodic
    if version:
        req["version"] = version
    if vinbound:
        req["vinbound"] = vinbound
    if voutbound:
        req["voutbound"] = voutbound
    return card.Transaction(req)


@validate_card_object
def signal(card):
    """Receive a Signal (a near-real-time Note) from Notehub. This request checks for an inbound signal from Notehub. If it finds a signal, this request returns the signal's body and deletes the signal. If there are multiple signals to receive, this request reads and deletes signals in FIFO (first in first out) order.

    Args:
        card (Notecard): The current Notecard object.

    Returns:
        dict: The result of the Notecard request.
    """
    req = {"req": "hub.signal"}
    return card.Transaction(req)


@validate_card_object
def status(card):
    """Display the current status of the Notecard's connection to Notehub.

    Args:
        card (Notecard): The current Notecard object.

    Returns:
        dict: The result of the Notecard request.
    """
    req = {"req": "hub.status"}
    return card.Transaction(req)


@validate_card_object
def sync(card, allow=None, in_=None, out_=None):
    """Manually initiates a sync with Notehub.

    Args:
        card (Notecard): The current Notecard object.
        allow (bool): Set to `true` to remove the Notecard from certain types of penalty boxes (the default is `false`).
        in_ (bool): Set to `true` to check Notehub for inbound Notefiles and environment variables. Required in NTN mode, where a `hub.sync` without this argument only sends outbound data. Over cellular and WiFi, a `hub.sync` already checks for inbound data, so this argument has no additional effect.
        out_ (bool): Set to `true` to only sync pending outbound Notefiles.

    Returns:
        dict: The result of the Notecard request.
    """
    req = {"req": "hub.sync"}
    if allow is not None:
        req["allow"] = allow
    if in_ is not None:
        req["in"] = in_
    if out_ is not None:
        req["out"] = out_
    return card.Transaction(req)


@validate_card_object
def syncStatus(card, sync=None):
    """Check on the status of a recently triggered or previous sync.

    Args:
        card (Notecard): The current Notecard object.
        sync (bool): `true` to start a sync if the Notecard has pending outbound data and no sync is already in progress.

    Returns:
        dict: The result of the Notecard request.
    """
    req = {"req": "hub.sync.status"}
    if sync is not None:
        req["sync"] = sync
    return card.Transaction(req)
