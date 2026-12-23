---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AI.NavMeshPath.GetCornersNonAlloc.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AI.NavMeshPath.GetCornersNonAlloc.html"
source_sha256: cfc7beb96a3607cadd49614ffb9c36d138964e802357cb9a20ecbb4b62175128
---

# [NavMeshPath](AI.NavMeshPath.md).GetCornersNonAlloc

## Declaration

```csharp
public int GetCornersNonAlloc(out Vector3[] results);
```

### Parameters

| Parameter | Description |
| --- | --- |
| results | Array to store path corners. |

### Returns

**int**
The number of corners along the path - including start and end points.

### Description

Calculate the corners for the path.

This function is similar to the [corners](AI.NavMeshPath-corners.md) property except that the results are returned in the supplied array.  
  
Note that this function expects the supplied array to have at least 2 elements.
