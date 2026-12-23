---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/TerrainTools.PaintDetailsToolUtility.CopyDetailPrototype.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/TerrainTools.PaintDetailsToolUtility.CopyDetailPrototype.html"
source_sha256: 959d4275cfe59ff1bbb9d725d616c1a13d371e6bc0678a77ab9f107e126d9e47
---

# [PaintDetailsToolUtility](TerrainTools.PaintDetailsToolUtility.md).CopyDetailPrototype

## Declaration

```csharp
public static int CopyDetailPrototype(Terrain terrain,
Terrain sourceTerrain,
int sourceDetail);
```

### Parameters

| Parameter | Description |
| --- | --- |
| terrain | The target terrain. |
| sourceTerrain | The source terrain. |
| sourceDetail | The index of the source detail. |

### Returns

**int**
Returns the index of the copied detail prototype.

### Description

Copies a detail prototype between two terrains.

Use this method when you need a copy of a detail prototype on a different terrain.
