---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Audio.GeneratorInstance.IRealtime.Process.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Audio.GeneratorInstance.IRealtime.Process.html"
source_sha256: 92bf752e33a0d880b1046125d048625c52d09e2898c620a4a8ce90540740b1e7
---

# [GeneratorInstance.IRealtime](Audio.GeneratorInstance.IRealtime.md).Process(RealtimeContext,Pipe,ChannelBuffer,Arguments)

## Declaration

```csharp

```

### Parameters

| Parameter | Description |
| --- | --- |
| context | The [RealtimeContext](Audio.RealtimeContext.md) associated with this call. Use this to process any nested [ProcessorInstance](Audio.ProcessorInstance.md)s or query/return data together with . |
| pipe | Cross-thread communications pipe. |
| buffer | The buffer your [GeneratorInstance](Audio.GeneratorInstance.md) will put its processing result into. |
| args | Addtional arguments. |

### Returns

**void**
A [Result](Networking.UnityWebRequest.Result.md) struct indicating amongst other things how many frames were actually written into .

### Description

Called when you're asked to produce the next segment of audio into .

Additional resources: [RealtimeContext.Process](Audio.RealtimeContext.Process.md)
