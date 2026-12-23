---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Experimental.Audio.AudioSampleProvider-sampleFramesOverflow.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Experimental.Audio.AudioSampleProvider-sampleFramesOverflow.html"
source_sha256: 30a8edfd84106d1248f943d209ead4f6788c0a0bdfa3a1761e228880c50d6bb7
---

**Experimental**: this API is experimental and might be changed or removed in the future.

# [AudioSampleProvider](Experimental.Audio.AudioSampleProvider.md).sampleFramesOverflow

## Declaration

```csharp

```

### Parameters

| Parameter | Description |
| --- | --- |
| value | The number of sample frames that were dropped due to the overflow. |

### Description

Invoked when the number of available sample frames goes beyond the maximum that fits in the internal buffer.

This event cannot be disabled like the sample frames available counterpart. It is not expected to be frequently emitted so it is not an important source of overhead.
