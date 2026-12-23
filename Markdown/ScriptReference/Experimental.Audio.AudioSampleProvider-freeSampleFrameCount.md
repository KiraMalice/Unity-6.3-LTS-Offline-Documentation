---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Experimental.Audio.AudioSampleProvider-freeSampleFrameCount.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Experimental.Audio.AudioSampleProvider-freeSampleFrameCount.html"
source_sha256: 7fca75e51cb0ccb33907f48004b0ba46b670aedd86b7d8d0a68b0ed45979304e
---

**Experimental**: this API is experimental and might be changed or removed in the future.

# [AudioSampleProvider](Experimental.Audio.AudioSampleProvider.md).freeSampleFrameCount

## Declaration

```csharp
public uint freeSampleFrameCount;
```

### Description

Number of sample frames that can still be written to by the sample producer before overflowing.

Letting the internal buffer overflow will emit the [AudioSampleProvider.sampleFramesOverflow](Experimental.Audio.AudioSampleProvider-sampleFramesOverflow.md) event and invoke the associated native handler set with [AudioSampleProvider.SetSampleFramesOverflowNativeHandler](Experimental.Audio.AudioSampleProvider.SetSampleFramesOverflowNativeHandler.md).
