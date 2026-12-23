---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/TerrainTools.PaintDetailsToolUtility.FindDetailPrototype.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/TerrainTools.PaintDetailsToolUtility.FindDetailPrototype.html"
source_sha256: ce211dca61c06881b2b77761bc1bf1443500b4a6d0fdb0812c8f3c456d7e89de
---

# [PaintDetailsToolUtility](TerrainTools.PaintDetailsToolUtility.md).FindDetailPrototype

## Declaration

```csharp
public static int FindDetailPrototype(Terrain terrain,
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
Returns the index position of the similar detail. Otherwise, returns an invalid index of -1.

### Description

Gets the index position of similar details between two terrains.

This method returns the index position of the detail within the target terrain that matches the detail on the source terrain.
If the same detail doesn't exist on the target terrain, then an invalid index is passed.
