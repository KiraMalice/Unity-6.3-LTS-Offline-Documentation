---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/XR.XRSettings-deviceEyeTextureDimension.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/XR.XRSettings-deviceEyeTextureDimension.html"
source_sha256: d9b782e948c8932212a65fab384d94426ca9660e2bb4f03d3656cbebbe7e9d28
---

# [XRSettings](XR.XRSettings.md).deviceEyeTextureDimension

## Declaration

```csharp
public static Rendering.TextureDimension deviceEyeTextureDimension;
```

### Description

Fetch the device eye texture dimension from the active stereo device.

If XR is enabled, this returns a TextureDimension configured by the stereo device. The device eye texture dimension represents the native stereo layout that the stereo device will use when submitting the back buffer to the stereo display.
