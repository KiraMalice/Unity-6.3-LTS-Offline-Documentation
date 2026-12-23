---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/TerrainData.GetMaximumHeightError.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/TerrainData.GetMaximumHeightError.html"
source_sha256: 82d42b7eb58b77e7535f87d78446bfea887baf94d0b447760e7ac8a3a7b0ba21
---

# [TerrainData](TerrainData.md).GetMaximumHeightError

## Declaration

```csharp
public float[] GetMaximumHeightError();
```

### Returns

**float[]**
Float array of maximum height error values.

### Description

Returns an array of tesselation maximum height error values per renderable terrain patch. The returned array can be modified and passed to [OverrideMaximumHeightError](TerrainData.OverrideMaximumHeightError.md).
