---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/TerrainTools.PaintContext-oldRenderTexture.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/TerrainTools.PaintContext-oldRenderTexture.html"
source_sha256: f0d16db6622d3b4a379899e825064eb695bf94b87fd4ad0cde8a7a61ff3d3bc3
---

# [PaintContext](TerrainTools.PaintContext.md).oldRenderTexture

## Declaration

```csharp
public RenderTexture oldRenderTexture;
```

### Description

(Read Only) The value of RenderTexture.active at the time CreateRenderTargets is called.

[PaintContext.Cleanup](TerrainTools.PaintContext.Cleanup.md) uses this value to restore the active RenderTexture to its original value.
In some cases, it may be necessary to manually restore the RenderTexture before calling Cleanup:  
`RenderTexture.active = PaintContext.oldRenderTexture;`  
  
  
 Additional resources: [PaintContext](TerrainTools.PaintContext.md), [PaintContext.Cleanup](TerrainTools.PaintContext.Cleanup.md)
