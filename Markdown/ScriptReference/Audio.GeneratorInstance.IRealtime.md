---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Audio.GeneratorInstance.IRealtime.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Audio.GeneratorInstance.IRealtime.html"
source_sha256: 5fba1137f98c798d7ad999d2787305bad28d582abf0a8a5bc8aafe49344acda9
---

# IRealtime

interface in
UnityEngine.Audio

  

Implements interfaces:[ICapabilities](Audio.GeneratorInstance.ICapabilities.md), [IRealtime](Audio.ProcessorInstance.IRealtime.md)

## Declaration

```csharp

```

### Description

The processing interface an implementation of a [GeneratorInstance](Audio.GeneratorInstance.md) must implement on a struct to be fully formed.

The processing side of a [ProcessorInstance](Audio.ProcessorInstance.md) receives various callbacks from a [RealtimeContext](Audio.RealtimeContext.md)
from the logical processing thread.
You can annotate this with Unity.Burst.BurstCompileAttribute to have it compiled with Burst.
  
  
Additional resources: ProcessorInstance.IRealtime

### Public Methods

| Method | Description |
| --- | --- |
| [Process](Audio.GeneratorInstance.IRealtime.Process.md) | Called when you're asked to produce the next segment of audio into . |
