---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AI.NavMesh.SetAreaCost.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AI.NavMesh.SetAreaCost.html"
source_sha256: d317e781d5fe0d2143d97c0c4ed8f810608083687dad779e2bf5dcdbe88d0724
---

# [NavMesh](AI.NavMesh.md).SetAreaCost

## Declaration

```csharp
public static void SetAreaCost(int areaIndex,
float cost);
```

### Parameters

| Parameter | Description |
| --- | --- |
| areaIndex | Index of the area to set. |
| cost | New cost. |

### Description

Sets the cost for finding path over geometry of the area type on all agents.

This will replace any custom area costs on all agents, and set the default cost for new agents that are created after calling the function. The cost must be larger than 1.0.  
  
Use [GetAreaFromName](AI.NavMesh.GetAreaFromName.md) to find the area index based on the name of the NavMesh area type.

```csharp
// ToggleWaterCost
using UnityEngine;
using UnityEngine.AI;

public class ToggleWaterCost : MonoBehaviour
{
    void Update()
    {
        if (Input.anyKeyDown)
        {
            // Make the water area 10x more costly to traverse.
            NavMesh.SetAreaCost(NavMesh.GetAreaFromName("water"), 10.0f);
        }
    }
}
```

Additional resources: [Areas and Costs](https://docs.unity3d.com/Packages/com.unity.ai.navigation@2.0/manual/AreasAndCosts.html) to learn how to use different Area types.
