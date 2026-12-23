---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Video.VideoSource.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Video.VideoSource.html"
source_sha256: c0f31b46296695808abbca11cbd800e4276f200a309c1fa270b162fa4c5257da
---

# VideoSource

enumeration

## Declaration

```csharp

```

### Description

Source of the video content for a VideoPlayer.

A VideoPlayer can contain valid references to both a [VideoClip](Video.VideoClip.md) and a URL at the same time. This enum expresses which of the two should be used for playback.

### Properties

| Property | Description |
| --- | --- |
| [VideoClip](Video.VideoSource.VideoClip.md) | Use the current clip as the video content source. |
| [Url](Video.VideoSource.Url.md) | Use the current URL as the video content source. |
