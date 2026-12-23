---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/SystemInfo.SupportsRandomWriteOnRenderTextureFormat.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/SystemInfo.SupportsRandomWriteOnRenderTextureFormat.html"
source_sha256: 058e194e55578de1712e7212e98d2e211a79408ae241458237cb73de78c7aceb
---

# [SystemInfo](SystemInfo.md).SupportsRandomWriteOnRenderTextureFormat

## Declaration

```csharp
public static bool SupportsRandomWriteOnRenderTextureFormat(RenderTextureFormat format);
```

### Parameters

| Parameter | Description |
| --- | --- |
| format | The format to look up. |

### Returns

**bool**
True if the format can be used for random access writes.

### Description

Tests if a RenderTextureFormat can be used with [RenderTexture.enableRandomWrite](RenderTexture-enableRandomWrite.md).

Random access write might not be supported on all [RenderTextureFormat](RenderTextureFormat.md) as this is API/driver/hardware dependent.
