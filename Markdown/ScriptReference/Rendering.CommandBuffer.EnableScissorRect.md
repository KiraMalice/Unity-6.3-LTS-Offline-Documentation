---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.CommandBuffer.EnableScissorRect.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.CommandBuffer.EnableScissorRect.html"
source_sha256: fb6b4e20efb8a059d59be25c32157c4796c09739e9e70fbd592f38f4f021fa30
---

# [CommandBuffer](Rendering.CommandBuffer.md).EnableScissorRect

## Declaration

```csharp
public void EnableScissorRect(Rect scissor);
```

### Parameters

| Parameter | Description |
| --- | --- |
| scissor | Viewport rectangle in pixel coordinates. |

### Description

Add a command to enable the hardware scissor rectangle.

This command can be used to clip regions of the screen from rendering.  
  
Additional resources: [DisableScissorRect](Rendering.CommandBuffer.DisableScissorRect.md).
