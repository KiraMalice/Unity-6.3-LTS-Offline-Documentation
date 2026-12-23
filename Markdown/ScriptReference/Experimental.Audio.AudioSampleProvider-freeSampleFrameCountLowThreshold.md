---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Experimental.Audio.AudioSampleProvider-freeSampleFrameCountLowThreshold.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Experimental.Audio.AudioSampleProvider-freeSampleFrameCountLowThreshold.html"
source_sha256: ee270227e5664813c9b7dfa9aa587c9f77e606f8baa59019f3c3fa067c42a023
---

**Experimental**: this API is experimental and might be changed or removed in the future.

# [AudioSampleProvider](Experimental.Audio.AudioSampleProvider.md).freeSampleFrameCountLowThreshold

## Declaration

```csharp
public uint freeSampleFrameCountLowThreshold;
```

### Description

When the free sample count falls below this threshold, the [AudioSampleProvider.sampleFramesAvailable](Experimental.Audio.AudioSampleProvider-sampleFramesAvailable.md) event and associated native is emitted.

The associated native event handler, set with Experimental.Audio.AudioSampleProvider.SetSampleFramesAvailableNativeEventHandler is also invoked.
