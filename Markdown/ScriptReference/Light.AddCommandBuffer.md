---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Light.AddCommandBuffer.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Light.AddCommandBuffer.html"
source_sha256: 245ddbef06fa1ad28e6230c688fcfe461c82a89694abac36a73bc66e4704119f
---

# [Light](Light.md).AddCommandBuffer

[Switch to Manual](../Manual/class-Light.md "Go to Light Component in the Manual")

## Declaration

```csharp
public void AddCommandBuffer(Rendering.LightEvent evt,
Rendering.CommandBuffer buffer);
```

## Declaration

```csharp
public void AddCommandBuffer(Rendering.LightEvent evt,
Rendering.CommandBuffer buffer,
Rendering.ShadowMapPass shadowPassMask);
```

### Parameters

| Parameter | Description |
| --- | --- |
| evt | When to execute the command buffer during rendering. |
| buffer | The buffer to execute. |
| shadowPassMask | A mask specifying which shadow passes to execute the buffer for. |

### Description

Add a command buffer to be executed at a specified place.

Multiple command buffers can be set to execute at the same light event (or even the same buffer can be added multiple times). To remove command buffer from execution, use [RemoveCommandBuffer](Light.RemoveCommandBuffer.md).  
  
Passing a shadow pass mask allows detailed control over which shadow passes will execute the buffer.  
  
**Important**: This API is compatible only with the Built-In Render Pipeline.  
  
Additional resources: [CommandBuffer](Rendering.CommandBuffer.md), [ShadowMapPass](Rendering.ShadowMapPass.md), [RemoveCommandBuffer](Light.RemoveCommandBuffer.md), [GetCommandBuffers](Light.GetCommandBuffers.md).
