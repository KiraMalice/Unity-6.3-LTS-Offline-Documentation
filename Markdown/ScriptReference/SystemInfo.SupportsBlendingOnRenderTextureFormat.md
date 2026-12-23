---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/SystemInfo.SupportsBlendingOnRenderTextureFormat.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/SystemInfo.SupportsBlendingOnRenderTextureFormat.html"
source_sha256: 9e3dff0d77653bc3e78d73f8597ec90bb85e996efacef96cf488d13f6127e59c
---

# [SystemInfo](SystemInfo.md).SupportsBlendingOnRenderTextureFormat

## Declaration

```csharp
public static bool SupportsBlendingOnRenderTextureFormat(RenderTextureFormat format);
```

### Parameters

| Parameter | Description |
| --- | --- |
| format | The format to look up. |

### Returns

**bool**
True if blending is supported on the given format.

### Description

Is blending supported on render texture format?

Returns `true` if graphics card supports blending on the given [RenderTextureFormat](RenderTextureFormat.md).  
  
Additional resources: [Render Texture assets](../Manual/class-RenderTexture.md), [RenderTexture](RenderTexture.md) class.
