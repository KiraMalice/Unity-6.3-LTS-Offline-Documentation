---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/XR.XRSettings-supportedDevices.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/XR.XRSettings-supportedDevices.html"
source_sha256: b348a1759f521a528e81d74bdcc3f2910fbdd4c9879c4d9967ff45c64b9f5b32
---

# [XRSettings](XR.XRSettings.md).supportedDevices

## Declaration

```csharp
public static string[] supportedDevices;
```

### Description

Returns a list of supported XR devices that were included at build time.

Any of these devices can be loaded with XRSettings.LoadDeviceByName. In order to get a device to show up in this list, it must be included at build time in [PlayerSettings](PlayerSettings.md).
