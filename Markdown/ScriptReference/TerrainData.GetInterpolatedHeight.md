---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/TerrainData.GetInterpolatedHeight.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/TerrainData.GetInterpolatedHeight.html"
source_sha256: 86ad3edbe1be99987b97ec8e9f5f77a9319f6103ecb8d8d220af6ddbd33cb419
---

# [TerrainData](TerrainData.md).GetInterpolatedHeight

## Declaration

```csharp
public float GetInterpolatedHeight(float x,
float y);
```

### Parameters

| Parameter | Description |
| --- | --- |
| x | X coordinate of the point in the range of [0, 1]. |
| y | Y coordinate of the point in the range of [0, 1]. |

### Description

Gets an interpolated height at a point x,y. The x and y coordinates are clamped to [0, 1].
