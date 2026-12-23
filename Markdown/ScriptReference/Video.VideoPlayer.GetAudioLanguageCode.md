---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Video.VideoPlayer.GetAudioLanguageCode.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Video.VideoPlayer.GetAudioLanguageCode.html"
source_sha256: d0f1d0acad493ba5653a4d1a3a946c35dc3a852b90596f9c4a197f9c742c5e33
---

# [VideoPlayer](Video.VideoPlayer.md).GetAudioLanguageCode

## Declaration

```csharp
public string GetAudioLanguageCode(ushort trackIndex);
```

### Parameters

| Parameter | Description |
| --- | --- |
| trackIndex | Index of the audio track to query. |

### Returns

**string**
Language code.

### Description

Returns the language code, if any, for the specified track.

For URL sources, this will only be set once the source preparation is completed. See [VideoPlayer.Prepare](Video.VideoPlayer.Prepare.md).
