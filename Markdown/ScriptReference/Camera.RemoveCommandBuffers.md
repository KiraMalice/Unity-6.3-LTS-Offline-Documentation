---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Camera.RemoveCommandBuffers.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Camera.RemoveCommandBuffers.html"
source_sha256: 732e2a3c4be4ff754f8d3234e11cff989b3a7f41545e6bed9d6d2828e258c0a4
---

# [Camera](Camera.md).RemoveCommandBuffers

[Switch to Manual](../Manual/class-Camera.md "Go to Camera Component in the Manual")

## Declaration

```csharp
public void RemoveCommandBuffers(Rendering.CameraEvent evt);
```

### Parameters

| Parameter | Description |
| --- | --- |
| evt | When to execute the command buffer during rendering. |

### Description

Remove command buffers from execution at a specified place.

This function removes all command buffers set on the specified camera event.
This API is only available with the Built-in renderer.  
  
Additional resources: [CommandBuffer](Rendering.CommandBuffer.md), [RemoveCommandBuffer](Camera.RemoveCommandBuffer.md), [RemoveAllCommandBuffers](Camera.RemoveAllCommandBuffers.md).
