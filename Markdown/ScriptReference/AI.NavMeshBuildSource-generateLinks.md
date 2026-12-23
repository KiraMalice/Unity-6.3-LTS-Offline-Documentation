---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AI.NavMeshBuildSource-generateLinks.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AI.NavMeshBuildSource-generateLinks.html"
source_sha256: fb85c25e731c63aa58f4f283ee6df4fe5578e5d50237c2439912f3b6c0d0a2a2
---

# [NavMeshBuildSource](AI.NavMeshBuildSource.md).generateLinks

## Declaration

```csharp
public bool generateLinks;
```

### Description

Enables the links generation for this object.

When build sources are obtained using [NavMeshBuilder.CollectSources](AI.NavMeshBuilder.CollectSources.md), this value can be affected by using [NavMeshBuildMarkup](AI.NavMeshBuildMarkup.md). If this value is `true` and links parameters are valid in [NavMeshBuildSettings](AI.NavMeshBuildSettings.md) this source will be considered during links generation.
