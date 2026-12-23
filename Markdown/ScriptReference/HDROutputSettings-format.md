---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/HDROutputSettings-format.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/HDROutputSettings-format.html"
source_sha256: d36c56cac94bb478057c7738a1b0bd0ba970514911650b6a79a862e125add8ef
---

# [HDROutputSettings](HDROutputSettings.md).format

## Declaration

```csharp
public RenderTextureFormat format;
```

### Description

The [RenderTextureFormat](RenderTextureFormat.md) of the display buffer for the active HDR display.

Accessing this member results in an exception if HDR is not available on the display. Use [HDROutputSettings.available](HDROutputSettings-available.md) for the display to check that HDR is available.
