---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/TerrainTools.DetailBrushRepresentation.GetStrength.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/TerrainTools.DetailBrushRepresentation.GetStrength.html"
source_sha256: 08e3fec69a5bce97251cb568e538d6d0527351e24fac1d516eb9dc7d1316e1a6
---

# [DetailBrushRepresentation](TerrainTools.DetailBrushRepresentation.md).GetStrength

## Declaration

```csharp
public float GetStrength(int ix,
int iy);
```

### Parameters

| Parameter | Description |
| --- | --- |
| ix | The x position of the brush offset. |
| iy | The y position of the brush offset. |

### Returns

**float**
Returns the strength at the passed in position.

### Description

Gets the strength at the passed in position.

---

## Declaration

```csharp
public float GetStrength(Vector2Int position);
```

### Parameters

| Parameter | Description |
| --- | --- |
| position | The position of the brush offset. |

### Returns

**float**
Returns the strength at the passed in position.

### Description

Gets the strength at the passed in position.

**Note:** This method is an overloaded method using a `Vector2Int` instead of two separate ints for position.
