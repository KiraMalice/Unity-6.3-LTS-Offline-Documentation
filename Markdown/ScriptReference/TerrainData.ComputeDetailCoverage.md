---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/TerrainData.ComputeDetailCoverage.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/TerrainData.ComputeDetailCoverage.html"
source_sha256: a3efd97d0e4ec362689ca1fe57c52379d33a5b49cacbf97535d1ee9969eab079
---

# [TerrainData](TerrainData.md).ComputeDetailCoverage

## Declaration

```csharp
public float ComputeDetailCoverage(int detailPrototypeIndex);
```

### Description

This function computes and returns the coverage (how many instances fit in a square unit) of a detail prototype, given its index.

Computes detail coverage. In [DetailScatterMode.CoverageMode](DetailScatterMode.CoverageMode.md), this coverage represents the number of scattered instances per unit squared, based on the detail prototype's size and density settings. Unavailable in [DetailScatterMode.InstanceCountMode](DetailScatterMode.InstanceCountMode.md).
