---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AI.NavMesh.GetAreaCost.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AI.NavMesh.GetAreaCost.html"
source_sha256: fcd26b7413f50bc709daa83346ec2e20f157615a9222066714ab9fba0081970f
---

# [NavMesh](AI.NavMesh.md).GetAreaCost

## Declaration

```csharp
public static float GetAreaCost(int areaIndex);
```

### Parameters

| Parameter | Description |
| --- | --- |
| areaIndex | Index of the area to get. |

### Description

Gets the cost for path finding over geometry of the area type.

The value applies to all agents unless you the value has been customized per agent by calling [NavMeshAgent.SetAreaCost](AI.NavMeshAgent.SetAreaCost.md).  
  
Use [GetAreaFromName](AI.NavMesh.GetAreaFromName.md) to find the area index based on the name of the [NavMesh](AI.NavMesh.md) area type.  
  
Additional resources: [Areas and Costs](https://docs.unity3d.com/Packages/com.unity.ai.navigation@2.0/manual/AreasAndCosts.html) to learn how to use different Area types.
