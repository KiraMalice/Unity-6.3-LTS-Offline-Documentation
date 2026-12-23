---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/SystemInfo-supportsStoreAndResolveAction.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/SystemInfo-supportsStoreAndResolveAction.html"
source_sha256: 222cbe52c946af23817847b07ef845abb9caf6a165f5c5d9c458b6cc5bc681c6
---

# [SystemInfo](SystemInfo.md).supportsStoreAndResolveAction

## Declaration

```csharp
public static bool supportsStoreAndResolveAction;
```

### Description

This property is true if the graphics API of the target build platform takes [RenderBufferStoreAction.StoreAndResolve](Rendering.RenderBufferStoreAction.StoreAndResolve.md) into account, false if otherwise.

Use this property to check if [RenderBufferStoreAction.StoreAndResolve](Rendering.RenderBufferStoreAction.StoreAndResolve.md) results in GPU storing the multisampled render target content.  
  
If false, the [RenderBufferStoreAction.StoreAndResolve](Rendering.RenderBufferStoreAction.StoreAndResolve.md) store actions fall back to [RenderBufferStoreAction.Resolve](Rendering.RenderBufferStoreAction.Resolve.md).  
  
Use this property to ensure that any multisampled render target content is stored and can be loaded correctly by any following [RenderBufferLoadAction.Load](Rendering.RenderBufferLoadAction.Load.md) load action.
