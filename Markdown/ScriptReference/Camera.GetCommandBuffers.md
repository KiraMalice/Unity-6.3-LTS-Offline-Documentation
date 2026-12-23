---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Camera.GetCommandBuffers.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Camera.GetCommandBuffers.html"
source_sha256: c2a48cfda9a01b8d05c88c319a5dd058a03d512f5f49bf96a82db251311b3696
---

# [Camera](Camera.md).GetCommandBuffers

[Switch to Manual](../Manual/class-Camera.md "Go to Camera Component in the Manual")

## Declaration

```csharp
public CommandBuffer[] GetCommandBuffers(Rendering.CameraEvent evt);
```

### Parameters

| Parameter | Description |
| --- | --- |
| evt | When to execute the command buffer during rendering. |

### Returns

**CommandBuffer[]**
Array of command buffers.

### Description

Get command buffers to be executed at a specified place. This API is only available with the Built-in renderer.

Additional resources: [CommandBuffer](Rendering.CommandBuffer.md), [AddCommandBuffer](Camera.AddCommandBuffer.md), [RemoveCommandBuffer](Camera.RemoveCommandBuffer.md).
