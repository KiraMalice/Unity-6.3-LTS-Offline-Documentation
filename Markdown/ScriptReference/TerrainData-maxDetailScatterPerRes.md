---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/TerrainData-maxDetailScatterPerRes.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/TerrainData-maxDetailScatterPerRes.html"
source_sha256: 3d34ea4c7e5353cdf609d94100705366910268f0ace857d4e44ae41325d6af7d
---

# [TerrainData](TerrainData.md).maxDetailScatterPerRes

## Declaration

```csharp
public int maxDetailScatterPerRes;
```

### Description

The maximum value of each sample in the detail map of the terrain data.

This value will depend on the set [DetailScatterMode](DetailScatterMode.md). In [DetailScatterMode.CoverageMode](DetailScatterMode.CoverageMode.md), values of up to 255 are stored.
In [DetailScatterMode.InstanceCountMode](DetailScatterMode.InstanceCountMode.md), values of up to 16 are stored.
