---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/XR.XRDisplaySubsystem.GetCullingParameters.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/XR.XRDisplaySubsystem.GetCullingParameters.html"
source_sha256: bbe6f10d0130c2eaf7ebe6963ed250c3a7f2b809e3a31b999abd1162265ae79f
---

# [XRDisplaySubsystem](XR.XRDisplaySubsystem.md).GetCullingParameters

## Declaration

```csharp
public void GetCullingParameters(Camera camera,
int cullingPassIndex,
out Rendering.ScriptableCullingParameters scriptableCullingParameters);
```

### Parameters

| Parameter | Description |
| --- | --- |
| camera | [Camera](Camera.md) for the basis of the culling view and frustum. |
| cullingPassIndex | Index of the culling pass obtained from [XRRenderPass.cullingPassIndex](XR.XRDisplaySubsystem.XRRenderPass-cullingPassIndex.md). |
| scriptableCullingParameters | Scriptable culling parameters to populate. |

### Description

Gets culling parameters for a specific culling pass index.

You can obtain a culling pass index from [XRRenderPass.cullingPassIndex](XR.XRDisplaySubsystem.XRRenderPass-cullingPassIndex.md).
