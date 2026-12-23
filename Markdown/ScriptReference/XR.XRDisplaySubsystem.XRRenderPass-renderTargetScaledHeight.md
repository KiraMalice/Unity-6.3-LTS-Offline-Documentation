---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/XR.XRDisplaySubsystem.XRRenderPass-renderTargetScaledHeight.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/XR.XRDisplaySubsystem.XRRenderPass-renderTargetScaledHeight.html"
source_sha256: dca7d8ab7b091baed4783b44fd6bf8ac840c27520a15e190de9acc4f881fe217
---

# [XRDisplaySubsystem.XRRenderPass](XR.XRDisplaySubsystem.XRRenderPass.md).renderTargetScaledHeight

## Declaration

```csharp
public int renderTargetScaledHeight;
```

### Description

The current, scaled height of the [XRRenderPass.renderTarget](XR.XRDisplaySubsystem.XRRenderPass-renderTarget.md) for this `renderPass`.

If dynamic scaling is not enabled or not supported, then the scaled height is equal to the [height](RenderTextureDescriptor-height.md) value of the texture's [descriptor](XR.XRDisplaySubsystem.XRRenderPass-renderTargetDesc.md).
