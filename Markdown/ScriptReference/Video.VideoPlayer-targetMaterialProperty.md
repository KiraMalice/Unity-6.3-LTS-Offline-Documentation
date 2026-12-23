---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Video.VideoPlayer-targetMaterialProperty.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Video.VideoPlayer-targetMaterialProperty.html"
source_sha256: f17a330b73846a99def8ca9654da1945eff730c7e307b111c06fe69afe019819
---

# [VideoPlayer](Video.VideoPlayer.md).targetMaterialProperty

## Declaration

```csharp
public string targetMaterialProperty;
```

### Description

[Material](Material.md) texture property which is targeted when [VideoPlayer.renderMode](Video.VideoPlayer-renderMode.md) is set to Video.VideoTarget.MaterialOverride.

The video is sent to every [Material](Material.md) in the [Renderer](Renderer.md) that has the targeted texture property. When this property is empty, the [VideoPlayer](Video.VideoPlayer.md) uses the name of the material's first [main texture](Material-mainTexture.md). If no main texture is found, the [VideoPlayer](Video.VideoPlayer.md) uses the name of the material's first texture property.
