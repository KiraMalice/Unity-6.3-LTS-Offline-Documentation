---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/HDROutputSettings-displayColorGamut.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/HDROutputSettings-displayColorGamut.html"
source_sha256: 3d3ec81ce5ab9346e10d910979d1b6d9085741ad27a8618860825f1beda85dd1
---

# [HDROutputSettings](HDROutputSettings.md).displayColorGamut

## Declaration

```csharp
public ColorGamut displayColorGamut;
```

### Description

The [ColorGamut](ColorGamut.md) used to output to the active HDR display.

Accessing this member results in an exception if HDR is not available on the display. Use [HDROutputSettings.available](HDROutputSettings-available.md) for the display to check that HDR is available.
