---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/TerrainTools.PaintContext-heightWorldSpaceSize.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/TerrainTools.PaintContext-heightWorldSpaceSize.html"
source_sha256: ac928a185802c636ac74df405950ed2af0a65b5c92bc6dec4bb175490035920b
---

# [PaintContext](TerrainTools.PaintContext.md).heightWorldSpaceSize

## Declaration

```csharp
public float heightWorldSpaceSize;
```

### Description

The height range (from Min to Max) of all Terrain tiles that this PaintContext touches in world space.

Unity uses this value to transform a height value from a world space Y-coordinate to a value in the [0, 1] range.
