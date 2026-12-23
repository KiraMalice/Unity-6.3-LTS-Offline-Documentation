---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.RenderTargetBinding-depthStoreAction.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.RenderTargetBinding-depthStoreAction.html"
source_sha256: 3ab998e44c0a9550d4aa1046694c1066dc9d568a5ef54af06deda66cb449105b
---

# [RenderTargetBinding](Rendering.RenderTargetBinding.md).depthStoreAction

## Declaration

```csharp
public Rendering.RenderBufferStoreAction depthStoreAction;
```

### Description

Store action for the depth/stencil buffer.

Not all platforms support store actions. If the platform you are using does not support store actions, [RenderBufferStoreAction.Store](Rendering.RenderBufferStoreAction.Store.md) will be used instead.
