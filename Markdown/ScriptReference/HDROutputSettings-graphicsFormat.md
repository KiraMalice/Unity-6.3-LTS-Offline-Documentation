---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/HDROutputSettings-graphicsFormat.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/HDROutputSettings-graphicsFormat.html"
source_sha256: e1fc6576b8c6a63fd66c310987ee949435a8b37e828f6d6292e5583ad2c1307a
---

# [HDROutputSettings](HDROutputSettings.md).graphicsFormat

## Declaration

```csharp
public Experimental.Rendering.GraphicsFormat graphicsFormat;
```

### Description

The [GraphicsFormat](Experimental.Rendering.GraphicsFormat.md) of the display buffer for the active HDR display.

Accessing this member results in an exception if HDR is not available on the display. Use [HDROutputSettings.available](HDROutputSettings-available.md) for the display to check that HDR is available.
Additional resources: [GraphicsFormat](Experimental.Rendering.GraphicsFormat.md).
