---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.RenderTargetBinding-colorStoreActions.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.RenderTargetBinding-colorStoreActions.html"
source_sha256: be792ce5169682048ad72737680fe6c609c16734dc90f9a85e51c26ea281e414
---

# [RenderTargetBinding](Rendering.RenderTargetBinding.md).colorStoreActions

## Declaration

```csharp
public RenderBufferStoreAction[] colorStoreActions;
```

### Description

Store actions for color buffers.

Not all platforms support store actions. If the platform you are using does not support store actions, [RenderBufferStoreAction.Store](Rendering.RenderBufferStoreAction.Store.md) will be used instead.
