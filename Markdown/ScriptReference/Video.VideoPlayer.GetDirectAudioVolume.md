---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Video.VideoPlayer.GetDirectAudioVolume.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Video.VideoPlayer.GetDirectAudioVolume.html"
source_sha256: b24d58aa46bb9dffcce947ea88b22dc40253bb28e0ad630fff053b0a659f1f71
---

# [VideoPlayer](Video.VideoPlayer.md).GetDirectAudioVolume

## Declaration

```csharp
public float GetDirectAudioVolume(ushort trackIndex);
```

### Parameters

| Parameter | Description |
| --- | --- |
| trackIndex | Track index for which the volume is queried. |

### Returns

**float**
Volume, between 0 and 1.

### Description

Return the direct-output volume for specified track.
