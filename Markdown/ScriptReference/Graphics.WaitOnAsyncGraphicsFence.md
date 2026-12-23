---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Graphics.WaitOnAsyncGraphicsFence.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Graphics.WaitOnAsyncGraphicsFence.html"
source_sha256: 417d14bf466883181b6da6101113cdda04a394f5ef4e8d29570edc4d49def092
---

# [Graphics](Graphics.md).WaitOnAsyncGraphicsFence

## Declaration

```csharp
public static void WaitOnAsyncGraphicsFence(Rendering.GraphicsFence fence);
```

## Declaration

```csharp
public static void WaitOnAsyncGraphicsFence(Rendering.GraphicsFence fence,
Rendering.SynchronisationStage stage = SynchronisationStage.PixelProcessing);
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
  
Additional resources: [GraphicsFence](Rendering.GraphicsFence.md), [Graphics.CreateGraphicsFence](Graphics.CreateGraphicsFence.md).
