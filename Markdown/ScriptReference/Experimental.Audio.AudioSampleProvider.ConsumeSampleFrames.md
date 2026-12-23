---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Experimental.Audio.AudioSampleProvider.ConsumeSampleFrames.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Experimental.Audio.AudioSampleProvider.ConsumeSampleFrames.html"
source_sha256: 30b117d32365232f5242c25b20a832af07997027d24ec8ece6367038cb675aa7
---

**Experimental**: this API is experimental and might be changed or removed in the future.

# [AudioSampleProvider](Experimental.Audio.AudioSampleProvider.md).ConsumeSampleFrames

## Declaration

```csharp
public uint ConsumeSampleFrames(NativeArray<float> sampleFrames);
```

### Parameters

| Parameter | Description |
| --- | --- |
| sampleFrames | Buffer where the consumed samples will be transferred. |

### Returns

**uint**
How many sample frames were written into the buffer passed in.

### Description

Consume sample frames from the internal buffer.

If Experimental.Audio.AudioSampleProvider.enableSilenacePadding is true, then the buffer passed in will be completely filled and padded with silence if there are less sample frames available than what the buffer can accommodate. Otherwise, the extra sample frames in the buffer will be left intact.
