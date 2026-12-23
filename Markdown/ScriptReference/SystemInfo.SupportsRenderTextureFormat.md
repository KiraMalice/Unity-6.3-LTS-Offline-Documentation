---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/SystemInfo.SupportsRenderTextureFormat.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/SystemInfo.SupportsRenderTextureFormat.html"
source_sha256: cf291cbe275779b7921dc690dafb19847d3c1ebb17c9d3038a9c81f17515ca0a
---

# [SystemInfo](SystemInfo.md).SupportsRenderTextureFormat

## Declaration

```csharp
public static bool SupportsRenderTextureFormat(RenderTextureFormat format);
```

### Parameters

| Parameter | Description |
| --- | --- |
| format | The format to look up. |

### Returns

**bool**
True if the format is supported.

### Description

Is render texture format supported?

Returns `true` if graphics card supports given [RenderTextureFormat](RenderTextureFormat.md).  
  
Additional resources: [Render Texture assets](../Manual/class-RenderTexture.md), [RenderTexture](RenderTexture.md) class.
