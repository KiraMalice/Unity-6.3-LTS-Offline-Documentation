---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Video.VideoPlayer.GetAudioSampleRate.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Video.VideoPlayer.GetAudioSampleRate.html"
source_sha256: 3b6c87d1644b1e96f73bc1dd39560fa0f28726f122f4924d2fd234c45c5cce5d
---

# [VideoPlayer](Video.VideoPlayer.md).GetAudioSampleRate

## Declaration

```csharp
public uint GetAudioSampleRate(ushort trackIndex);
```

### Parameters

| Parameter | Description |
| --- | --- |
| trackIndex | Index of the audio track to query. |

### Returns

**uint**
The sampling rate in Hertz.

### Description

Gets the audio track sampling rate in Hertz.

For URL sources, this will only be set once the source preparation is completed. See [VideoPlayer.Prepare](Video.VideoPlayer.Prepare.md).
