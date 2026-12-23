---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Experimental.Audio.AudioSampleProvider-enableSilencePadding.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Experimental.Audio.AudioSampleProvider-enableSilencePadding.html"
source_sha256: c63aeb7c669f992157ecc5a74bfcbf33d9d10517c5bd88e221b8826f260a7c1c
---

**Experimental**: this API is experimental and might be changed or removed in the future.

# [AudioSampleProvider](Experimental.Audio.AudioSampleProvider.md).enableSilencePadding

## Declaration

```csharp
public bool enableSilencePadding;
```

### Description

If true, buffers produced by ConsumeSampleFrames will get padded when silence if there are less available than asked for. Otherwise, the extra sample frames in the buffer will be left unchanged.

Without silence padding, [AudioSampleProvider.ConsumeSampleFrames](Experimental.Audio.AudioSampleProvider.ConsumeSampleFrames.md) will return how many sample frames of the buffer passed were acutally written to, using the available sample frames, and the rest of the buffer will be left intact.  
  
With silence padding enabled, the method will completely fill the buffer passed in and provide silence if needed, in case there were not enough available sample frames.
