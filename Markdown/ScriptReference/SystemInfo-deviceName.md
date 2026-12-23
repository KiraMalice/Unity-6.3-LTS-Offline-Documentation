---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/SystemInfo-deviceName.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/SystemInfo-deviceName.html"
source_sha256: ce153cd29d643c4271732eefb84832c23d7cc56cf46e8e65a95dbd8f248140e6
---

# [SystemInfo](SystemInfo.md).deviceName

## Declaration

```csharp
public static string deviceName;
```

### Description

The user defined name of the device (Read Only).

This is typically the name of the device as it appears on the networks.  
  
**Android**: There's no API for returning the device name. Therefore, Unity attempts to read `device_name` and `bluetooth_name` from secure system settings. If no value is found, `<unknown>` string is returned.  
  
Will return [SystemInfo.unsupportedIdentifier](SystemInfo-unsupportedIdentifier.md) on platforms which don't support this property.  
  
Additional resources: [deviceModel](SystemInfo-deviceModel.md).
