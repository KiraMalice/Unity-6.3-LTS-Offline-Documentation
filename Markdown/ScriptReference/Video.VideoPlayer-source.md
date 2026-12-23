---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Video.VideoPlayer-source.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Video.VideoPlayer-source.html"
source_sha256: 96181f4082da306b8c2e03d811a253c2b0c8cf4deafc4404beff97f995eae9e7
---

# [VideoPlayer](Video.VideoPlayer.md).source

## Declaration

```csharp
public Video.VideoSource source;
```

### Description

The source that the [VideoPlayer](Video.VideoPlayer.md) uses for playback.

It is valid to set both a [VideoClip](Video.VideoClip.md) and a URL in the [VideoPlayer](Video.VideoPlayer.md). This property controls which one will get used for playback.
When setting a new clip or URL, the source will automatically change to make the associated type current.  
  
**Note:** On WebGL, only [VideoSource.Url](Video.VideoSource.Url.md) is supported.
