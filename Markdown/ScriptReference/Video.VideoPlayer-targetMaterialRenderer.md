---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Video.VideoPlayer-targetMaterialRenderer.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Video.VideoPlayer-targetMaterialRenderer.html"
source_sha256: 4145388d1aeb90c1d62fa6cae325c09d95765d3b5c87f800867ae40a6bf298c9
---

# [VideoPlayer](Video.VideoPlayer.md).targetMaterialRenderer

## Declaration

```csharp
public Renderer targetMaterialRenderer;
```

### Description

[Renderer](Renderer.md) which is targeted when [VideoPlayer.renderMode](Video.VideoPlayer-renderMode.md) is set to Video.VideoTarget.MaterialOverride

Setting this to null causes the [VideoPlayer](Video.VideoPlayer.md) to use the first [Renderer](Renderer.md) of the current [GameObject](GameObject.md).
