---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/TerrainTools.TerrainPaintToolWithOverlaysBase.OnPaint.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/TerrainTools.TerrainPaintToolWithOverlaysBase.OnPaint.html"
source_sha256: 38d7b39e6dfe4271a57d9e1016c627a5dc343eb754cf0470abab8f440aabfd25
---

# [TerrainPaintToolWithOverlaysBase](TerrainTools.TerrainPaintToolWithOverlaysBase.md).OnPaint

## Declaration

```csharp
public bool OnPaint(Terrain terrain,
TerrainTools.IOnPaint editContext);
```

### Parameters

| Parameter | Description |
| --- | --- |
| terrain | Active Terrain object. |
| editContext | Interface used to communicate between Editor and Paint tools. |

### Returns

**bool**
Return true to temporarily hide tree, grass, and detail layers on the terrain.

### Description

Custom Terrain Tool paint callback.
