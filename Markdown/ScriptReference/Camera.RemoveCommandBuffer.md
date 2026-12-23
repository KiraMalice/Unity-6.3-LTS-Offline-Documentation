---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Camera.RemoveCommandBuffer.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Camera.RemoveCommandBuffer.html"
source_sha256: 4ae3c026956a795882dcf0c15458aee93fa3c209cf4c78adafaa7bde8144010b
---

# [Camera](Camera.md).RemoveCommandBuffer

[Switch to Manual](../Manual/class-Camera.md "Go to Camera Component in the Manual")

## Declaration

```csharp
public void RemoveCommandBuffer(Rendering.CameraEvent evt,
Rendering.CommandBuffer buffer);
```

### Parameters

| Parameter | Description |
| --- | --- |
| evt | When to execute the command buffer during rendering. |
| buffer | The buffer to execute. |

### Description

Remove command buffer from execution at a specified place.

If the same buffer is added multiple times on this camera event, all occurrences of it will be removed.
This API is only available with the Built-in renderer.  
  
Additional resources: [CommandBuffer](Rendering.CommandBuffer.md), [RemoveCommandBuffers](Camera.RemoveCommandBuffers.md), [RemoveAllCommandBuffers](Camera.RemoveAllCommandBuffers.md), [AddCommandBuffer](Camera.AddCommandBuffer.md), [GetCommandBuffers](Camera.GetCommandBuffers.md).
