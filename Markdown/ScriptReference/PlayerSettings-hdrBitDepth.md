---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/PlayerSettings-hdrBitDepth.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/PlayerSettings-hdrBitDepth.html"
source_sha256: e536297155a2a6378dca5140b331bdd566779c489e7b03ebc1f27764ccea9086
---

# [PlayerSettings](PlayerSettings.md).hdrBitDepth

[Switch to Manual](../Manual/class-PlayerSettings.md "Go to PlayerSettings Component in the Manual")

## Declaration

```csharp
public static HDRDisplayBitDepth hdrBitDepth;
```

### Description

The number of bits in each color channel for swap chain buffers.

The bit count defines the method Unity uses to render content to the display.
When set to `10`, Unity uses the R10G10B10A2 buffer format, Rec2020 primaries, and ST2084 PQ encoding.
When set to `16`, Unity uses the R16G16B16A16 buffer format, Rec709 primaries, and linear color (no encoding).
