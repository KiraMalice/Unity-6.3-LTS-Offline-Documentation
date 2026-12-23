---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Light.RemoveCommandBuffer.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Light.RemoveCommandBuffer.html"
source_sha256: 4abf81f033c1b8d4829182bffc33ec6c38842be784747c132def9f491d00d6de
---

# [Light](Light.md).RemoveCommandBuffer

[Switch to Manual](../Manual/class-Light.md "Go to Light Component in the Manual")

## Declaration

```csharp
public void RemoveCommandBuffer(Rendering.LightEvent evt,
Rendering.CommandBuffer buffer);
```

### Parameters

| Parameter | Description |
| --- | --- |
| evt | When to execute the command buffer during rendering. |
| buffer | The buffer to execute. |

### Description

Remove command buffer from execution at a specified place.

If the same buffer is added multiple times on this light event, all occurrences of it will be removed.  
  
**Important**: This API is compatible only with the Built-In Render Pipeline.  
  
Additional resources: [CommandBuffer](Rendering.CommandBuffer.md), [RemoveCommandBuffers](Light.RemoveCommandBuffers.md), [RemoveAllCommandBuffers](Light.RemoveAllCommandBuffers.md), [AddCommandBuffer](Light.AddCommandBuffer.md), [GetCommandBuffers](Light.GetCommandBuffers.md).
