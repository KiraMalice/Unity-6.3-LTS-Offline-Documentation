---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/XR.XRDisplaySubsystem.GetRenderTextureForRenderPass.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/XR.XRDisplaySubsystem.GetRenderTextureForRenderPass.html"
source_sha256: 3d3be8c36fa5d8f103a1fbe19d41e4ee5107d60f7d8bed08cdaf11d6644eecd2
---

# [XRDisplaySubsystem](XR.XRDisplaySubsystem.md).GetRenderTextureForRenderPass

## Declaration

```csharp
public RenderTexture GetRenderTextureForRenderPass(int renderPass);
```

### Parameters

| Parameter | Description |
| --- | --- |
| renderPass | The render pass index to get the render texture for. |

### Returns

**RenderTexture**
The render texture associated with that render pass, or null if not found.

### Description

Given a render pass, return the RenderTexture instance backing that render pass. If the render pass is invalid, or if the render texture does not exist, return null.
