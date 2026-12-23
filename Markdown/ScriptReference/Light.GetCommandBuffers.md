---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Light.GetCommandBuffers.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Light.GetCommandBuffers.html"
source_sha256: 4f0da64e639df2de6e53e5948028e275cb91702dbac01f319071f9a58e927c19
---

# [Light](Light.md).GetCommandBuffers

[Switch to Manual](../Manual/class-Light.md "Go to Light Component in the Manual")

## Declaration

```csharp
public CommandBuffer[] GetCommandBuffers(Rendering.LightEvent evt);
```

### Parameters

| Parameter | Description |
| --- | --- |
| evt | When to execute the command buffer during rendering. |

### Returns

**CommandBuffer[]**
Array of command buffers.

### Description

Get command buffers to be executed at a specified place.

**Important**: This API is compatible only with the Built-In Render Pipeline.  
  
Additional resources: [CommandBuffer](Rendering.CommandBuffer.md), [AddCommandBuffer](Light.AddCommandBuffer.md), [RemoveCommandBuffer](Light.RemoveCommandBuffer.md).
