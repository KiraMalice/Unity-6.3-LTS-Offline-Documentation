---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Media.MediaEncoder.AddSamples.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Media.MediaEncoder.AddSamples.html"
source_sha256: cfef442a86ac2872bf8b3ce37816a8f0a129621bc6291d09e4cf271ed090bd2d
---

# [MediaEncoder](Media.MediaEncoder.md).AddSamples

## Declaration

```csharp
public bool AddSamples(ushort trackIndex,
NativeArray<float> interleavedSamples);
```

## Declaration

```csharp
public bool AddSamples(NativeArray<float> interleavedSamples);
```

### Parameters

| Parameter | Description |
| --- | --- |
| trackIndex | Index of the track to which sample frames will be added. |
| interleavedSamples | Sample frames to add. Samples are expected to be interleaved. |

### Returns

**bool**
True if the operation succeeded. False otherwise.

### Description

Appends sample frames to the specified audio track.

Keep the number of video frames and audio samples aligned so that each track is syncrhonized as much as possible. For instance, a file with 30FPS video and 48KHz video, each addition of one video frame should be followed by the addition of a buffer of 1600 sample frames.
