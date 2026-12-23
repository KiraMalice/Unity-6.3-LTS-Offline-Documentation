---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Audio.ProcessorInstance.Pipe.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Audio.ProcessorInstance.Pipe.html"
source_sha256: a973e520b0dd8b0ab8aa07781afecd00d39fd26622d8c4845adfd9ffebe738de
---

**Removed**

# Pipe

struct in
UnityEngine.Audio

/

Implemented in:[UnityEngine.AudioModule](UnityEngine.AudioModule.md)

## Declaration

```csharp
Obsolete
```

### Description

A bi-directional communication system typically between two logical threads.

One thread is referred to as "control" (main thread typically) and one as "realtime" (audio thread typically).
Using [ControlContext](Audio.ControlContext.md) and [RealtimeContext](Audio.RealtimeContext.md) as keys to the APIs,
you can read data the other thread sent you or send data back.
