---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/TerrainData.OverrideMinMaxPatchHeights.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/TerrainData.OverrideMinMaxPatchHeights.html"
source_sha256: 38e407a9651094ad145e99cc6989b070efa75c7fb7be158c6e9415b6577e2b66
---

# [TerrainData](TerrainData.md).OverrideMinMaxPatchHeights

## Declaration

```csharp
public void OverrideMinMaxPatchHeights(PatchExtents[] minMaxHeights);
```

### Parameters

| Parameter | Description |
| --- | --- |
| minMaxHeights | Array of minimum and maximum terrain patch height values. |

### Description

Override the minimum and maximum patch heights for every renderable terrain patch. Note that the overriden values get reset when the terrain resolution is changed and stays unchanged when the terrain heightmap is painted or changed via script.
