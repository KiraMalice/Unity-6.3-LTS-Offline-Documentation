---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.RenderTargetBinding-colorLoadActions.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.RenderTargetBinding-colorLoadActions.html"
source_sha256: 3e4e472b37c3ba7cba5cde8587561b02afb1e6bf760a49c050cc916122a7ee34
---

# [RenderTargetBinding](Rendering.RenderTargetBinding.md).colorLoadActions

## Declaration

```csharp
public RenderBufferLoadAction[] colorLoadActions;
```

### Description

Load actions for color buffers.

Not all platforms support load actions. If the platform you are using does not support load actions, [RenderBufferLoadAction.Load](Rendering.RenderBufferLoadAction.Load.md) will be used instead.
