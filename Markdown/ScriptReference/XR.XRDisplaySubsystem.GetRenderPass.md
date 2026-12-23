---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/XR.XRDisplaySubsystem.GetRenderPass.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/XR.XRDisplaySubsystem.GetRenderPass.html"
source_sha256: 98b5f9a350c28d172c073c1c22c45e77d9ac6365f3f82b1cbcac61b0159afd16
---

# [XRDisplaySubsystem](XR.XRDisplaySubsystem.md).GetRenderPass

## Declaration

```csharp
public void GetRenderPass(int renderPassIndex,
out XR.XRDisplaySubsystem.XRRenderPass renderPass);
```

### Parameters

| Parameter | Description |
| --- | --- |
| renderPassIndex | The index of the render pass to get. Must be less than [GetRenderPassCount](XR.XRDisplaySubsystem.GetRenderPassCount.md). |
| renderPass | Render pass to populate. |

### Description

Gets an [XRRenderPass](XR.XRDisplaySubsystem.XRRenderPass.md) of a specific index.
