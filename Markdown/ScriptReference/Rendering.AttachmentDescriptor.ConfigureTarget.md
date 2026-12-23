---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.AttachmentDescriptor.ConfigureTarget.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.AttachmentDescriptor.ConfigureTarget.html"
source_sha256: d65e2fa3faf155e570e858817a35e1722080908e30153cddfc58184f3e72cae3
---

# [AttachmentDescriptor](Rendering.AttachmentDescriptor.md).ConfigureTarget

## Declaration

```csharp
public void ConfigureTarget(Rendering.RenderTargetIdentifier target,
bool loadExistingContents,
bool storeResults);
```

### Parameters

| Parameter | Description |
| --- | --- |
| tgt | The surface to use as the backing storage for this AttachmentDescriptor. |
| loadExistingContents | Whether to read in the existing contents of the surface when the RenderPass starts. |
| storeResults | Whether to store the rendering results of the attachment when the RenderPass ends. |

### Description

Binds this AttachmentDescriptor to the given target surface.

This method sets the backing storage of this AttachmentDescriptor to the given target surface.  
  
If loadExistingContents is true, changes [loadAction](Rendering.AttachmentDescriptor-loadAction.md) to RenderBufferStoreAction.Load unless the load action is already set to RenderBufferStoreAction.Clear, in which case this parameter is ignored.  
  
If `storeResults` is true, changes [storeAction](Rendering.AttachmentDescriptor-storeAction.md) to either [RenderBufferStoreAction.Store](Rendering.RenderBufferStoreAction.Store.md) or [RenderBufferStoreAction.StoreAndResolve](Rendering.RenderBufferStoreAction.StoreAndResolve.md) depending on whether the `resolveAttachment` was configured or not.  
  
Note: If you call both [ConfigureResolveTarget](Rendering.AttachmentDescriptor.ConfigureResolveTarget.md) with `storeResults` set to `true` and `ConfigureTarget`, Unity stores both the resolved and unresolved MSAA surfaces respectively in `resolveTarget` and `loadStoreTarget`. This means Unity writes more data to memory.
