---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Camera.AddCommandBuffer.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Camera.AddCommandBuffer.html"
source_sha256: dee9e26f0018d53457ac4203fecca655bf9d704280d7b1dbc20a8a227c4c87bc
---

# [Camera](Camera.md).AddCommandBuffer

[Switch to Manual](../Manual/class-Camera.md "Go to Camera Component in the Manual")

## Declaration

```csharp
public void AddCommandBuffer(Rendering.CameraEvent evt,
Rendering.CommandBuffer buffer);
```

### Parameters

| Parameter | Description |
| --- | --- |
| evt | When to execute the command buffer during rendering. |
| buffer | The buffer to execute. |

### Description

Add a command buffer to be executed at a specified place.

Multiple command buffers can be set to execute at the same camera event (or even the same buffer can be added multiple times). To remove command buffer from execution, use [RemoveCommandBuffer](Camera.RemoveCommandBuffer.md).
This API is only available with the Built-in renderer.  
  
Additional resources: [CommandBuffer](Rendering.CommandBuffer.md), [RemoveCommandBuffer](Camera.RemoveCommandBuffer.md), [GetCommandBuffers](Camera.GetCommandBuffers.md).
