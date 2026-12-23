---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.AttachmentDescriptor.ConfigureResolveTarget.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.AttachmentDescriptor.ConfigureResolveTarget.html"
source_sha256: 29aa94861edf7f91f0cd15c9c695983bf10930fa5c78a0044651a8ad01a8e60a
---

# [AttachmentDescriptor](Rendering.AttachmentDescriptor.md).ConfigureResolveTarget

## Declaration

```csharp
public void ConfigureResolveTarget(Rendering.RenderTargetIdentifier target);
```

### Parameters

| Parameter | Description |
| --- | --- |
| tgt | The target surface to receive the MSAA-resolved pixels. |

### Description

When the renderpass that uses this attachment ends, resolve the MSAA surface into the given target.

Changes [storeAction](Rendering.AttachmentDescriptor-storeAction.md) to either [RenderBufferStoreAction.Resolve](Rendering.RenderBufferStoreAction.Resolve.md) or [RenderBufferStoreAction.StoreAndResolve](Rendering.RenderBufferStoreAction.StoreAndResolve.md) depending on whether [ConfigureTarget](Rendering.AttachmentDescriptor.ConfigureTarget.md) has also been called. The target surface format must match the format given in the constructor, and the dimensions of the target surface must match the values given in RenderPass constructor. The target surface must not have MSAA enabled.  
  
 Note: If you call both `ConfigureResolveTarget` with `storeResults` set to `true` and [ConfigureTarget](Rendering.AttachmentDescriptor.ConfigureTarget.md), Unity stores both the resolved and unresolved MSAA surfaces respectively in `resolveTarget` and `loadStoreTarget`. This means Unity writes more data to memory.
