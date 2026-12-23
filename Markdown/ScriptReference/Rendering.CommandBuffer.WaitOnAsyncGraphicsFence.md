---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.CommandBuffer.WaitOnAsyncGraphicsFence.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.CommandBuffer.WaitOnAsyncGraphicsFence.html"
source_sha256: 521d6fab5c44c51de40f2b3ddb74279b9fb1b304d9b784b4a6e971dbaad5d541
---

# [CommandBuffer](Rendering.CommandBuffer.md).WaitOnAsyncGraphicsFence

## Declaration

```csharp
public void WaitOnAsyncGraphicsFence(Rendering.GraphicsFence fence);
```

## Declaration

```csharp
public void WaitOnAsyncGraphicsFence(Rendering.GraphicsFence fence,
Rendering.SynchronisationStage stage);
```

## Declaration

```csharp
public void WaitOnAsyncGraphicsFence(Rendering.GraphicsFence fence,
Rendering.SynchronisationStageFlags stage);
```

### Parameters

| Parameter | Description |
| --- | --- |
| fence | The [GraphicsFence](Rendering.GraphicsFence.md) the GPU waits for. The `fenceType` of the graphics fence must be [GraphicsFenceType.AsyncQueueSynchronisation](Rendering.GraphicsFenceType.AsyncQueueSynchronisation.md). |
| stage | Which [SynchronisationStage](Rendering.SynchronisationStage.md) to wait for. |

### Description

Instructs the GPU to pause processing of the queue until it passes through the [GraphicsFence](Rendering.GraphicsFence.md) fence.

This method returns immediately on the CPU. Only GPU processing is affected by the graphics fence.  
  
You can use the `stage` parameter to wait until the start of the next item's vertex or pixel processing. On some platforms, there's a gap between the end of vertex processing and the start of pixel processing in a draw call. If the last command was a compute shader dispatch, Unity ignores `stage`.  
  
This method only works on platforms that support fences. Use [SystemInfo.supportsGraphicsFence](SystemInfo-supportsGraphicsFence.md) to check if a platform supports fences.  
  
It's possible to create circular dependencies with this function that deadlock the GPU. See [GraphicsFence](Rendering.GraphicsFence.md) for more information.  
  
Additional resources: [GraphicsFence](Rendering.GraphicsFence.md), [CommandBuffer.CreateGraphicsFence](Rendering.CommandBuffer.CreateGraphicsFence.md).
