---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/XR.XRDisplaySubsystem.GetSharedDepthTextureForRenderPass.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/XR.XRDisplaySubsystem.GetSharedDepthTextureForRenderPass.html"
source_sha256: f5c8d84941a3bd4711b21dd48bc12692b568cae40a8a8ceea4127447c3279228
---

# [XRDisplaySubsystem](XR.XRDisplaySubsystem.md).GetSharedDepthTextureForRenderPass

## Declaration

```csharp
public RenderTexture GetSharedDepthTextureForRenderPass(int renderPass);
```

### Parameters

| Parameter | Description |
| --- | --- |
| renderPass | The render pass index to get the shared depth buffer render texture for. |

### Returns

**RenderTexture**
The shared depth buffer render texture associated with that render pass, or null if not found.

### Description

Given a render pass, return the shared depth buffer RenderTexture instance backing that render pass. If the render pass is invalid, or if the render texture does not exist, return null.
