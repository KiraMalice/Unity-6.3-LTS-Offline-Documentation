---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Graphics.CreateAsyncGraphicsFence.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Graphics.CreateAsyncGraphicsFence.html"
source_sha256: fcec4bdcff2c3a98247ef6c553af8834a246814f4134270f775bb4a9972e9385
---

# [Graphics](Graphics.md).CreateAsyncGraphicsFence

## Declaration

```csharp
public static Rendering.GraphicsFence CreateAsyncGraphicsFence(Rendering.SynchronisationStage stage = SynchronisationStage.PixelProcessing);
```

## Declaration

```csharp
public static Rendering.GraphicsFence CreateAsyncGraphicsFence();
```

### Parameters

| Parameter | Description |
| --- | --- |
| stage | Which [SynchronisationStage](Rendering.SynchronisationStage.md) to insert the fence after. |

### Returns

**GraphicsFence**
Returns a new [GraphicsFence](Rendering.GraphicsFence.md).

### Description

Shortcut for calling [Graphics.CreateGraphicsFence](Graphics.CreateGraphicsFence.md) with [GraphicsFenceType.AsyncQueueSynchronisation](Rendering.GraphicsFenceType.AsyncQueueSynchronisation.md) as the first parameter.

Additional resources: [GraphicsFence](Rendering.GraphicsFence.md), [Graphics.WaitOnAsyncGraphicsFence](Graphics.WaitOnAsyncGraphicsFence.md), [CommandBuffer.WaitOnAsyncGraphicsFence](Rendering.CommandBuffer.WaitOnAsyncGraphicsFence.md).
