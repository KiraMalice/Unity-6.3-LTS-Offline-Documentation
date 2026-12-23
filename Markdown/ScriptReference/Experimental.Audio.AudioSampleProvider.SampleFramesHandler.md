---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Experimental.Audio.AudioSampleProvider.SampleFramesHandler.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Experimental.Audio.AudioSampleProvider.SampleFramesHandler.html"
source_sha256: 913c542de7013bf088b5c9972724642b24ff25132b5377610ef0d244fb0617fa
---

**Experimental**: this API is experimental and might be changed or removed in the future.

# [AudioSampleProvider](Experimental.Audio.AudioSampleProvider.md).SampleFramesHandler

## Declaration

```csharp
public delegate void SampleFramesHandler(Experimental.Audio.AudioSampleProvider provider,
uint sampleFrameCount);
```

### Parameters

| Parameter | Description |
| --- | --- |
| provider | Provider emitting the event. |
| sampleFrameCount | How many sample frames are available, or were dropped, depending on the event. |

### Description

Delegate for sample frame events.
