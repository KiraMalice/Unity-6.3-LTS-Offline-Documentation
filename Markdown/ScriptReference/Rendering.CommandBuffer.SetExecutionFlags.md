---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.CommandBuffer.SetExecutionFlags.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.CommandBuffer.SetExecutionFlags.html"
source_sha256: e65a3bb7b383d078e157f915ca878990b90aa181ad05ffd20ff169fe0f9f62e5
---

# [CommandBuffer](Rendering.CommandBuffer.md).SetExecutionFlags

## Declaration

```csharp
public void SetExecutionFlags(Rendering.CommandBufferExecutionFlags flags);
```

### Parameters

| Parameter | Description |
| --- | --- |
| flags | The flags to set. |

### Description

Set flags describing the intention for how the command buffer will be executed.

Setting execution flags to any value other than none allows exceptions to be thrown when issuing commands that are not compatible with the intended method of execution.
For example, command buffers intended for use with async compute cannot contain commands that are used purely for rendering.
This method can only be called against empty command buffers, so call it immediately after construction or after calling [CommandBuffer.Clear](Rendering.CommandBuffer.Clear.md).
