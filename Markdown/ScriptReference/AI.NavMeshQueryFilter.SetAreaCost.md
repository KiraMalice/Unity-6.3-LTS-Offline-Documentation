---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AI.NavMeshQueryFilter.SetAreaCost.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AI.NavMeshQueryFilter.SetAreaCost.html"
source_sha256: 6e5619268b783dc7bde1ba8bca130902cb1cfdc855e0a417166125179c5d3b96
---

# [NavMeshQueryFilter](AI.NavMeshQueryFilter.md).SetAreaCost

## Declaration

```csharp
public void SetAreaCost(int areaIndex,
float cost);
```

### Parameters

| Parameter | Description |
| --- | --- |
| areaIndex | The area index to set the cost for. |
| cost | The cost for the supplied area index. |

### Description

Sets the pathfinding cost multiplier for this filter for a given area type.

Calling SetAreaCost the first time on a NavMeshQueryFilter object causes an internal allocation of the maximum 32 cost modifiers.
