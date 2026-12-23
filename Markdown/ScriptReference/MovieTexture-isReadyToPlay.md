---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/MovieTexture-isReadyToPlay.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/MovieTexture-isReadyToPlay.html"
source_sha256: ceab21d69d07d940bab9cf4424d7fa0adf34abdf8cdfcaf667622e6abf47c526
---

**Removed**

# [MovieTexture](MovieTexture.md).isReadyToPlay

[Switch to Manual](../Manual/class-MovieTexture.md "Go to MovieTexture Component in the Manual")

## Declaration

```csharp
Obsolete 

public bool isReadyToPlay;
```

### Description

MovieTexture has been removed. Use [VideoPlayer](Video.VideoPlayer.md) instead.

If the movie is downloading from a web site, this returns if enough data has been downloaded so playback should be able to start without interruptions.
For movies not associated with a web stream, this value always returns true.
