---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Audio.RootOutputInstance.IRealtime.EndProcessing.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Audio.RootOutputInstance.IRealtime.EndProcessing.html"
source_sha256: 0ae1837a4c81f2e402457709be6bf80a16161d1e97c5e65c423ad519bfb49cd6
---

# [RootOutputInstance.IRealtime](Audio.RootOutputInstance.IRealtime.md).EndProcessing(RealtimeContext,Pipe,ChannelBuffer)

## Declaration

```csharp

```

### Parameters

| Parameter | Description |
| --- | --- |
| output | A buffer with the same size as the [AudioFormat](Audio.AudioFormat.md) passed into RootOutputInstance.IControl\_1.Configure. |

### Description

Return the main result of your computation to the system in .

The contents written to will be additively added to the main audio output.
