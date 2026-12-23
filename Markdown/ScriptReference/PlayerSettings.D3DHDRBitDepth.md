---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/PlayerSettings.D3DHDRBitDepth.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/PlayerSettings.D3DHDRBitDepth.html"
source_sha256: 4222c6981e8c685e65b9a581f05e08f120352e85540656497a111366ca5f9cef
---

**Removed**

# [PlayerSettings](PlayerSettings.md).D3DHDRBitDepth

[Switch to Manual](../Manual/class-PlayerSettings.md "Go to PlayerSettings Component in the Manual")

## Declaration

```csharp
Obsolete 

public static D3DHDRDisplayBitDepth D3DHDRBitDepth;
```

### Description

The number of bits in each color channel for swap chain buffers. (Direct3D 11 and Direct3D 12 mode).

The bit count also defines the method Unity uses to render content to the display.
When set to `10`, Unity will use R10G10B10A2 buffer format, Rec2020 primaries and ST2084 PQ encoding.
When set to `16`, Unity will use R16G16B16A16 buffer format, Rec709 primaries and linear color (no encoding).
