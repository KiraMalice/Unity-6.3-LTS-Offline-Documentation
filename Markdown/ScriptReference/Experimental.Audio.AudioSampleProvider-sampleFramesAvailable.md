---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Experimental.Audio.AudioSampleProvider-sampleFramesAvailable.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Experimental.Audio.AudioSampleProvider-sampleFramesAvailable.html"
source_sha256: 3637a3c0494a16591b6496f5652a41bb149d6020af36645539a543467cd1ec2c
---

**Experimental**: this API is experimental and might be changed or removed in the future.

# [AudioSampleProvider](Experimental.Audio.AudioSampleProvider.md).sampleFramesAvailable

## Declaration

```csharp

```

### Parameters

| Parameter | Description |
| --- | --- |
| value | Number of available sample frames. |

### Description

Invoked when the number of available sample frames goes beyond the threshold set with [AudioSampleProvider.freeSampleFrameCountLowThreshold](Experimental.Audio.AudioSampleProvider-freeSampleFrameCountLowThreshold.md).

This event is only emitted when Experimental.Audio.AudioSampleProvider.enableSampleFramesAvailableEvent is set to true.
