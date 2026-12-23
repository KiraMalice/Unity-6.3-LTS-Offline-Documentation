---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/TerrainLayer-maskMapTexture.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/TerrainLayer-maskMapTexture.html"
source_sha256: 3ec8c569d01839eb1c92a77d12ab0c26862ab85eb77d56cbdfe811a4b7e4d0ba
---

# [TerrainLayer](TerrainLayer.md).maskMapTexture

[Switch to Manual](../Manual/class-TerrainLayer.md "Go to TerrainLayer Component in the Manual")

## Declaration

```csharp
public Texture2D maskMapTexture;
```

### Description

The mask map texture used by the terrain layer.

The content of each channel varies by the terrain shader. For HDRP TerrainLit shader, the channels are:  
  
R: Height - used when doing height based blending  
G: Smoothness  
B: Metallic.
