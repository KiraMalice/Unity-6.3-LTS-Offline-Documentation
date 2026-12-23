---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/BatteryStatus.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/BatteryStatus.html"
source_sha256: fe3adf9a2ac9323b9afc145063420112db6a53536b5d2b5f019db3c06b974652
---

# BatteryStatus

enumeration

## Declaration

```csharp

```

### Description

Enumeration for [SystemInfo.batteryStatus](SystemInfo-batteryStatus.md) which represents the current status of the device's battery.

### Properties

| Property | Description |
| --- | --- |
| [Unknown](BatteryStatus.Unknown.md) | The device's battery status cannot be determined. If battery status is not available on your target platform, SystemInfo.batteryStatus will return this value. |
| [Charging](BatteryStatus.Charging.md) | Device is plugged in and charging. |
| [Discharging](BatteryStatus.Discharging.md) | Device is unplugged and discharging. |
| [NotCharging](BatteryStatus.NotCharging.md) | Device is plugged in, but is not charging. |
| [Full](BatteryStatus.Full.md) | Device is plugged in and the battery is full. |
