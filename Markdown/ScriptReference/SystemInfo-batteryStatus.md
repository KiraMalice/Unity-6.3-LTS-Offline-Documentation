---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/SystemInfo-batteryStatus.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/SystemInfo-batteryStatus.html"
source_sha256: d670accbfdaa0cd0966847cb8d94614e4b8abc4d32a5d0cf7c4cb87e91087420
---

# [SystemInfo](SystemInfo.md).batteryStatus

## Declaration

```csharp
public static BatteryStatus batteryStatus;
```

### Description

Returns the current status of the device's battery (Read Only).

See the [BatteryStatus](BatteryStatus.md) enumeration for possible values.  
  
The battery status includes information about whether the device is plugged in to a power source and whether the battery is charging. If battery status is not available on your target platform, this property returns [BatteryStatus.Unknown](BatteryStatus.Unknown.md).  
  
Additional resources: [batteryLevel](SystemInfo-batteryLevel.md).
