---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/XR.XRDisplaySubsystem.XRRenderPass-renderTargetScaledWidth.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/XR.XRDisplaySubsystem.XRRenderPass-renderTargetScaledWidth.html"
source_sha256: 5b24ea070dac8f2740b8f4be3e78b14168854f145f1915d272d009b4a325228a
---

# [XRDisplaySubsystem.XRRenderPass](XR.XRDisplaySubsystem.XRRenderPass.md).renderTargetScaledWidth

## Declaration

```csharp
public int renderTargetScaledWidth;
```

### Description

The current, scaled width of the [XRRenderPass.renderTarget](XR.XRDisplaySubsystem.XRRenderPass-renderTarget.md) for this `renderPass`.

If dynamic scaling is not enabled or not supported, then the scaled width is equal to the [width](RenderTextureDescriptor-width.md) value of the texture's [descriptor](XR.XRDisplaySubsystem.XRRenderPass-renderTargetDesc.md).
