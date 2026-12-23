---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/XR.XRDisplaySubsystem.XRRenderPass.GetRenderParameter.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/XR.XRDisplaySubsystem.XRRenderPass.GetRenderParameter.html"
source_sha256: 5f34c2cb1bbd5a06d034911b3f7c801c1cd11609c825e5f9cee053c89275c24e
---

# [XRDisplaySubsystem.XRRenderPass](XR.XRDisplaySubsystem.XRRenderPass.md).GetRenderParameter

## Declaration

```csharp
public void GetRenderParameter(Camera camera,
int renderParameterIndex,
out XR.XRDisplaySubsystem.XRRenderParameter renderParameter);
```

### Parameters

| Parameter | Description |
| --- | --- |
| camera | [Camera](Camera.md) for the basis of the view and projection. |
| renderParameterIndex | Index of the render parameter to get. Must be less than GetRenderParameterCount. |
| renderParameter | [XRRenderParameter](XR.XRDisplaySubsystem.XRRenderParameter.md) to populate. |

### Description

Gets an [XRRenderParameter](XR.XRDisplaySubsystem.XRRenderParameter.md) for a specific [XRRenderPass](XR.XRDisplaySubsystem.XRRenderPass.md).
