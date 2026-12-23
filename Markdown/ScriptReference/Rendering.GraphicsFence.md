---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.GraphicsFence.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.GraphicsFence.html"
source_sha256: b986a94012cb56a23335f30a9137079245aa2517ebeba8e257e3d6736c5006c0
---

# GraphicsFence

struct in
UnityEngine.Rendering

/

Implemented in:[UnityEngine.CoreModule](UnityEngine.CoreModule.md)

## Declaration

```csharp

```

### Description

Used to manage synchronisation between tasks on async compute queues and the graphics queue.

Not all platforms support graphics fences. See [SystemInfo.supportsGraphicsFence](SystemInfo-supportsGraphicsFence.md).  
  
A [GraphicsFence](Rendering.GraphicsFence.md) represents a point during GPU processing after a specific compute shader dispatch or draw call has completed. It can be used to achieve synchronisation between tasks running on the async compute queues or the graphics queue by having one or more queues wait until a given fence has passed. This is an important consideration when working with async compute because the various tasks running at the same time on the graphics queue and the async compute queues are key to improving GPU performance.  
  
You don't need to use a graphics fence to synchronise a GPU task writing to a resource and another GPU task reading the resource. Unity handles these resource dependencies automatically.  
  
You must create a graphics fence using [Graphics.CreateGraphicsFence](Graphics.CreateGraphicsFence.md) or [CommandBuffer.CreateGraphicsFence](Rendering.CommandBuffer.CreateGraphicsFence.md), otherwise Unity raises an exception.  
  
It's possible to create circular dependencies that deadlock the GPU. Unity detects circular dependencies in the Editor, and raises exceptions if any dependencies exist after calls to the following:

- [Graphics.CreateGraphicsFence](Graphics.CreateGraphicsFence.md)
- [Graphics.ExecuteCommandBuffer](Graphics.ExecuteCommandBuffer.md)
- [Graphics.ExecuteCommandBufferAsync](Graphics.ExecuteCommandBufferAsync.md)
- [ScriptableRenderContext.ExecuteCommandBuffer](Rendering.ScriptableRenderContext.ExecuteCommandBuffer.md)
- [ScriptableRenderContext.ExecuteCommandBufferAsync](Rendering.ScriptableRenderContext.ExecuteCommandBufferAsync.md)

Additional resources: [CommandBuffer.WaitOnAsyncGraphicsFence](Rendering.CommandBuffer.WaitOnAsyncGraphicsFence.md), [Graphics.ExecuteCommandBuffer](Graphics.ExecuteCommandBuffer.md), [Graphics.ExecuteCommandBufferAsync](Graphics.ExecuteCommandBufferAsync.md), [ScriptableRenderContext.ExecuteCommandBuffer](Rendering.ScriptableRenderContext.ExecuteCommandBuffer.md), [ScriptableRenderContext.ExecuteCommandBufferAsync](Rendering.ScriptableRenderContext.ExecuteCommandBufferAsync.md).

### Properties

| Property | Description |
| --- | --- |
| [passed](Rendering.GraphicsFence-passed.md) | true if GPU execution has passed the processing point where you inserted the GraphicsFence, otherwise false. |
