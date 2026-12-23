---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/TerrainData.GetPatchMinMaxHeights.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/TerrainData.GetPatchMinMaxHeights.html"
source_sha256: 4677ff5001379951924a8c3a412dbaf78f863b0ccc4538eb1665a47a677e5f6d
---

# [TerrainData](TerrainData.md).GetPatchMinMaxHeights

## Declaration

```csharp
public PatchExtents[] GetPatchMinMaxHeights();
```

### Returns

**PatchExtents[]**
Minimum and maximum height values for each patch.

### Description

Returns an array of min max height values for all the renderable patches in a terrain. The returned array can be modified and then passed to [OverrideMinMaxPatchHeights](TerrainData.OverrideMinMaxPatchHeights.md).
