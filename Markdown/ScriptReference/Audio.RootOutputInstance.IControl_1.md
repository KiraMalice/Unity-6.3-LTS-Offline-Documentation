---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Audio.RootOutputInstance.IControl_1.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Audio.RootOutputInstance.IControl_1.html"
source_sha256: 309f7ce8b08d65becc25828f0719637f5013e0e8c456013f58eebe114edc369c
---

# RootOutputInstance<T0>

interface in
UnityEngine.Audio

  

Implements interfaces:[ProcessorInstance<T0>](Audio.ProcessorInstance.IControl_1.md)

## Declaration

```csharp

```

### Description

The control interface an implementation of a [RootOutputInstance](Audio.RootOutputInstance.md) must implement on a struct to be fully formed.

The control side of a [ProcessorInstance](Audio.ProcessorInstance.md) receives various callbacks from a [ControlContext](Audio.ControlContext.md)
from the logical control thread.
You can annotate this with Unity.Burst.BurstCompileAttribute to have it compiled with Burst.
  
  
Additional resources: ProcessorInstance.IControl\_1

### Public Methods

| Method | Description |
| --- | --- |
| [Configure](Audio.RootOutputInstance.IControl_1.Configure.md) | Called to configure the RootOutputInstance before it is used, and when the audio system reconfigures. |
