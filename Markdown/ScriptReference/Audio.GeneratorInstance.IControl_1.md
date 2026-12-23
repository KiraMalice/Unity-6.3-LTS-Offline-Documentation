---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Audio.GeneratorInstance.IControl_1.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Audio.GeneratorInstance.IControl_1.html"
source_sha256: 0c3194ee37ed9578ee6a43c082bac191493bb4f94a43fa247a076e81902265bf
---

# GeneratorInstance<T0>

interface in
UnityEngine.Audio

  

Implements interfaces:[ProcessorInstance<T0>](Audio.ProcessorInstance.IControl_1.md)

## Declaration

```csharp

```

### Description

The control interface an implementation of a [GeneratorInstance](Audio.GeneratorInstance.md) must implement on a struct to be fully formed.

The control side of a [ProcessorInstance](Audio.ProcessorInstance.md) receives various callbacks from a [ControlContext](Audio.ControlContext.md)
from the logical control thread.
You can annotate this with Unity.Burst.BurstCompileAttribute to have it compiled with Burst.
  
  
Additional resources: ProcessorInstance.IControl\_1

### Public Methods

| Method | Description |
| --- | --- |
| [Configure](Audio.GeneratorInstance.IControl_1.Configure.md) | Called to configure the GeneratorInstance before it is used, and when the audio system reconfigures. A default implementation will set the and based on the . |
