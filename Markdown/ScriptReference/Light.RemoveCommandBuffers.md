---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Light.RemoveCommandBuffers.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Light.RemoveCommandBuffers.html"
source_sha256: 33e32c25ccd8b3706524cd9698b1475bf1de3092fd3be38794e566aca9fd7afd
---

# [Light](Light.md).RemoveCommandBuffers

[Switch to Manual](../Manual/class-Light.md "Go to Light Component in the Manual")

## Declaration

```csharp
public void RemoveCommandBuffers(Rendering.LightEvent evt);
```

### Parameters

| Parameter | Description |
| --- | --- |
| evt | When to execute the command buffer during rendering. |

### Description

Remove command buffers from execution at a specified place.

This function removes all command buffers set on the specified light event.  
  
**Important**: This API is compatible only with the Built-In Render Pipeline.  
  
Additional resources: [CommandBuffer](Rendering.CommandBuffer.md), [RemoveCommandBuffer](Light.RemoveCommandBuffer.md), [RemoveAllCommandBuffers](Light.RemoveAllCommandBuffers.md).
