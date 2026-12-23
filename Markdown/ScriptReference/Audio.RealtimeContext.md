---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Audio.RealtimeContext.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Audio.RealtimeContext.html"
source_sha256: e0dc57e71e5f79eace604a28546d85b0dfb8189e4250b129a1ec7462d149d61f
---

# RealtimeContext

struct in
UnityEngine.Audio

/

Implemented in:[UnityEngine.AudioModule](UnityEngine.AudioModule.md)

  

Implements interfaces:[IContext](Audio.ProcessorInstance.IContext.md)

## Declaration

```csharp

```

### Description

A temporary context tied to a particular mix cycle, and generally passed along when processing [ProcessorInstance](Audio.ProcessorInstance.md)s.

This also gives access to communicating data together with a ProcessorInstance.Pipe.
  
  
Additional resources: [ControlContext.Manual.BeginMix](Audio.ControlContext.Manual.BeginMix.md)

### Properties

| Property | Description |
| --- | --- |
| [dspTime](Audio.RealtimeContext-dspTime.md) | The DSP time at which the mix cycle began. |
| [isCreated](Audio.RealtimeContext-isCreated.md) | True if this context was ever created. |

### Public Methods

| Method | Description |
| --- | --- |
| [Process](Audio.RealtimeContext.Process.md) | Manually process this particular GeneratorInstance. |
