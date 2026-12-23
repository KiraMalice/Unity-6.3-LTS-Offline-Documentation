---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AI.NavMeshQueryFilter.GetAreaCost.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AI.NavMeshQueryFilter.GetAreaCost.html"
source_sha256: 12213fbdf382c37cc80ee3be9715bb9e837c31a6a0627b0ce29ece78f9213c52
---

# [NavMeshQueryFilter](AI.NavMeshQueryFilter.md).GetAreaCost

## Declaration

```csharp
public float GetAreaCost(int areaIndex);
```

### Parameters

| Parameter | Description |
| --- | --- |
| areaIndex | Index to retreive the cost for. |

### Returns

**float**
The cost multiplier for the supplied area index.

### Description

Returns the area cost multiplier for the given area type for this filter.

The default value is 1.
