---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/TerrainTools.PaintTreesDetailsContext.Create.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/TerrainTools.PaintTreesDetailsContext.Create.html"
source_sha256: 53e75601a12e070dddff75f1e69353fb27373ecb33c697c53b2b6f7d20cf830b
---

# [PaintTreesDetailsContext](TerrainTools.PaintTreesDetailsContext.md).Create

## Declaration

```csharp
public static TerrainTools.PaintTreesDetailsContext Create(Terrain terrain,
Vector2 uv);
```

### Parameters

| Parameter | Description |
| --- | --- |
| terrain | The Terrain object. |
| uv | The current UV position on the terrain. |

### Returns

**PaintTreesDetailsContext**
Returns an object representing the scattering context information.

### Description

Initializes and returns a scattering context object.

Use this method to create a PaintTreesDetailsContext object.
Use this object to track neighboring terrains and their UVs.  
  
 Additional resources: [PaintDetailsToolUtility.FindDetailPrototype](TerrainTools.PaintDetailsToolUtility.FindDetailPrototype.md)
