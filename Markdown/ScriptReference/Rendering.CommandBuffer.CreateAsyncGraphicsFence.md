---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.CommandBuffer.CreateAsyncGraphicsFence.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.CommandBuffer.CreateAsyncGraphicsFence.html"
source_sha256: 332dae0e670665d1509fd6387813bcfee019ed0d15e804e383de1a06c25ec45d
---

# [CommandBuffer](Rendering.CommandBuffer.md).CreateAsyncGraphicsFence

## Declaration

```csharp
public Rendering.GraphicsFence CreateAsyncGraphicsFence();
```

## Declaration

```csharp
public Rendering.GraphicsFence CreateAsyncGraphicsFence(Rendering.SynchronisationStage stage);
```

### Parameters

| Parameter | Description |
| --- | --- |
| stage | Which [SynchronisationStage](Rendering.SynchronisationStage.md) to insert the fence after. |

### Returns

**GraphicsFence**
Returns a new [GraphicsFence](Rendering.GraphicsFence.md).

### Description

Shortcut for calling [CommandBuffer.CreateGraphicsFence](Rendering.CommandBuffer.CreateGraphicsFence.md) with [GraphicsFenceType.AsyncQueueSynchronisation](Rendering.GraphicsFenceType.AsyncQueueSynchronisation.md) as the first parameter.

Additional resources: [GraphicsFence](Rendering.GraphicsFence.md), [Graphics.WaitOnAsyncGraphicsFence](Graphics.WaitOnAsyncGraphicsFence.md), [CommandBuffer.WaitOnAsyncGraphicsFence](Rendering.CommandBuffer.WaitOnAsyncGraphicsFence.md).
