---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Audio.RootOutputInstance.IRealtime.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Audio.RootOutputInstance.IRealtime.html"
source_sha256: 864f4f637215653fdc61b37ad38812367e7717ce1c76d25310430354950cd9d3
---

# IRealtime

interface in
UnityEngine.Audio

  

Implements interfaces:[IRealtime](Audio.ProcessorInstance.IRealtime.md)

## Declaration

```csharp

```

### Description

The processing interface an implementation of a [RootOutputInstance](Audio.RootOutputInstance.md) must implement on a struct to be fully formed.

The processing side of a [ProcessorInstance](Audio.ProcessorInstance.md) receives various callbacks from a [RealtimeContext](Audio.RealtimeContext.md)
from the logical processing thread.
You can annotate this with Unity.Burst.BurstCompileAttribute to have it compiled with Burst.
  
  
Additional resources: ProcessorInstance.IRealtime

### Public Methods

| Method | Description |
| --- | --- |
| [EarlyProcessing](Audio.RootOutputInstance.IRealtime.EarlyProcessing.md) | Perform any tasks necessary before any other resource managed by this RootOutputInstance is being used by anything else. |
| [EndProcessing](Audio.RootOutputInstance.IRealtime.EndProcessing.md) | Return the main result of your computation to the system in . |
| [Process](Audio.RootOutputInstance.IRealtime.Process.md) | Schedule your main body of work in parallel to everything else. If you are using jobs, you are required to manually keep track of dependencies and finish them later. |
| [RemovedFromProcessing](Audio.RootOutputInstance.IRealtime.RemovedFromProcessing.md) | Called potentially after a sequence of ProcessorInstance.IRealtime.Update, when a ProcessorInstance has been disposed from eg. ControlContext.Destroy. |
