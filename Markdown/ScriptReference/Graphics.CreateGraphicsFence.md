---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Graphics.CreateGraphicsFence.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Graphics.CreateGraphicsFence.html"
source_sha256: 2f5780cfbdf9b358ae9d6b32e4947e602c91abf254138a74f2feaf340b86bb20
---

# [Graphics](Graphics.md).CreateGraphicsFence

## Declaration

```csharp
public static Rendering.GraphicsFence CreateGraphicsFence(Rendering.GraphicsFenceType fenceType,
Rendering.SynchronisationStageFlags stage = SynchronisationStage.PixelProcessing);
```

## Declaration

```csharp

```

### Parameters

| Parameter | Description |
| --- | --- |
| fenceType | The [GraphicsFenceType](Rendering.GraphicsFenceType.md) to create. Currently the only supported value is [GraphicsFenceType.AsyncQueueSynchronisation](Rendering.GraphicsFenceType.AsyncQueueSynchronisation.md). |
| stage | Which [SynchronisationStage](Rendering.SynchronisationStage.md) to insert the fence after. |

### Returns

**GraphicsFence**
Returns a new [GraphicsFence](Rendering.GraphicsFence.md).

### Description

Creates a [GraphicsFence](Rendering.GraphicsFence.md).

The GPU passes through the `GraphicsFence` fence after it completes the `Blit`, `Clear`, `Draw`, `Dispatch` or texture copy command you sent before this call. This includes commands from [command buffers](Rendering.CommandBuffer.md) that the GPU executes immediately before you create the fence.  
  
You can use the `stage` parameter to insert the [GraphicsFence](Rendering.GraphicsFence.md) fence after the end of either vertex or pixel processing. On some platforms, there's a gap between the end of vertex processing and the start of pixel processing in a draw call.  
  
If the previous command was a compute shader dispatch, Unity ignores `stage`.  
  
Some platforms cannot differentiate between the end of vertex processing and the end of pixel processing. On these platforms, you'll get the same results regardless of whether you use [SynchronisationStage.PixelProcessing](Rendering.SynchronisationStage.PixelProcessing.md) or [SynchronisationStage.VertexProcessing](Rendering.SynchronisationStage.VertexProcessing.md) as the value for `stage`.  
  
If you call `CreateGraphicsFence` on a platform that doesn't support fences, the fence has no function, and the methods [Graphics.WaitOnAsyncGraphicsFence](Graphics.WaitOnAsyncGraphicsFence.md) and [CommandBuffer.WaitOnAsyncGraphicsFence](Rendering.CommandBuffer.WaitOnAsyncGraphicsFence.md) do nothing. Use [SystemInfo.supportsGraphicsFence](SystemInfo-supportsGraphicsFence.md) to check if a platform supports fences.  
  
Additional resources: [GraphicsFence](Rendering.GraphicsFence.md), [Graphics.WaitOnAsyncGraphicsFence](Graphics.WaitOnAsyncGraphicsFence.md), [CommandBuffer.WaitOnAsyncGraphicsFence](Rendering.CommandBuffer.WaitOnAsyncGraphicsFence.md).
