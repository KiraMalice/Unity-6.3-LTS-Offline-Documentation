---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/TerrainTools.TerrainPaintUtility.GetCopyTerrainLayerMaterial.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/TerrainTools.TerrainPaintUtility.GetCopyTerrainLayerMaterial.html"
source_sha256: 32f40273a776221773fe74ae9e7e695be31691c8d0db71d55d48888622d23b48
---

# [TerrainPaintUtility](TerrainTools.TerrainPaintUtility.md).GetCopyTerrainLayerMaterial

## Declaration

```csharp
public static Material GetCopyTerrainLayerMaterial();
```

### Returns

**Material**
Built in "Hidden/Terrain/TerrainLayerUtils" material.

### Description

Returns the default copy terrain layer material.

This material is used by PaintTexture operations.
Pass 0 is used to select a channel from the alphamap and copy it into a single channel intermediary texture
Pass 1 is used to copy from the single channel intermediary texture back into the source alphamap.
