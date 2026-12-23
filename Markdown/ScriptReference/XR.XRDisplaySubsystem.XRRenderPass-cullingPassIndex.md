---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/XR.XRDisplaySubsystem.XRRenderPass-cullingPassIndex.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/XR.XRDisplaySubsystem.XRRenderPass-cullingPassIndex.html"
source_sha256: 7f6c42e344d5a9ccd67c3599e0a812d20264b49047dfd4a6bc77a3af345625f5
---

# [XRDisplaySubsystem.XRRenderPass](XR.XRDisplaySubsystem.XRRenderPass.md).cullingPassIndex

## Declaration

```csharp
public int cullingPassIndex;
```

### Description

An index that a render pipeline can pass to [XRDisplaySubsystem.GetCullingParameters](XR.XRDisplaySubsystem.GetCullingParameters.md) to obtain culling information.

Multiple [render passes](XR.XRDisplaySubsystem.XRRenderPass.md) can share the same index. This means that the renderer only needs to cull once, and can reuse the result of the culling for all render passes that use the same index.
