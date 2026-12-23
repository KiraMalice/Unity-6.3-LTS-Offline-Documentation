---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.RenderTargetBinding-depthLoadAction.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.RenderTargetBinding-depthLoadAction.html"
source_sha256: f1cae5605f255c5b6635938c152b4de81d9c7780f3173622c104b957aa357c80
---

# [RenderTargetBinding](Rendering.RenderTargetBinding.md).depthLoadAction

## Declaration

```csharp
public Rendering.RenderBufferLoadAction depthLoadAction;
```

### Description

Load action for the depth/stencil buffer.

Not all platforms support load actions. If the platform you are using does not support load actions, [RenderBufferLoadAction.Load](Rendering.RenderBufferLoadAction.Load.md) will be used instead.
