---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Video.VideoPlayer-texture.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Video.VideoPlayer-texture.html"
source_sha256: 4ed5942ff6ff6037bd699ca09eeb74526b11a4ab6774d2a1da366cd4c2902f16
---

# [VideoPlayer](Video.VideoPlayer.md).texture

## Declaration

```csharp
public Texture texture;
```

### Description

Internal texture in which video content is placed. (Read Only)

The texture is used to send the video content to the desired target. When the [VideoPlayer.renderMode](Video.VideoPlayer-renderMode.md) is set to Video.VideoTarget.APIOnly, the content is still accessible from scripts using this property.
