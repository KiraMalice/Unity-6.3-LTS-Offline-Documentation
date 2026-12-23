---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Audio.RealtimeContext.Process.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Audio.RealtimeContext.Process.html"
source_sha256: b22790587da8fbbaba806a51b1cd4b9474b019775a39f246be533d7897978832
---

# [RealtimeContext](Audio.RealtimeContext.md).Process

## Declaration

```csharp
public Networking.UnityWebRequest.Result Process(Audio.GeneratorInstance generatorInstance,
ChannelBuffer buffer,
DedicatedServer.Arguments args);
```

### Parameters

| Parameter | Description |
| --- | --- |
| context | The [RealtimeContext](Audio.RealtimeContext.md) associated with this call. You either get this from your own callback, or from [ControlContext.Manual.BeginMix](Audio.ControlContext.Manual.BeginMix.md). |
| args | Additional arguments passed along, which can be default-initialized. |
| buffer | The buffer the [GeneratorInstance](Audio.GeneratorInstance.md) will put its processing result into. |

### Returns

**Result**
A [Result](Networking.UnityWebRequest.Result.md) struct indicating amongst other things how many frames were actually written into .

### Description

Manually process this particular [GeneratorInstance](Audio.GeneratorInstance.md).

In most use cases, you would not call this directly, but rather have the audio system call it for you.
If you are yourself nesting a [GeneratorInstance](Audio.GeneratorInstance.md) inside another [ProcessorInstance](Audio.ProcessorInstance.md), you would call this.
  
  
Additional resources: System.Diagnostics.Process
