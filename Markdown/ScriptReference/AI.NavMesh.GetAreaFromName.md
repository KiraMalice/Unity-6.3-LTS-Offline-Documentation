---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AI.NavMesh.GetAreaFromName.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AI.NavMesh.GetAreaFromName.html"
source_sha256: 14fcebf587a14e2ad0d5d3fa065ad210bb4b7d89e5094ec7f24da199146b1511
---

# [NavMesh](AI.NavMesh.md).GetAreaFromName

## Declaration

```csharp
public static int GetAreaFromName(string areaName);
```

### Parameters

| Parameter | Description |
| --- | --- |
| areaName | Name of the area to look up. |

### Returns

**int**
Index if the specified area name exists, or -1 if no area type has the specified name.

### Description

Returns the area index for a named NavMesh area type.

```csharp
// NearestPointOnWater
using UnityEngine;
using UnityEngine.AI;

public class NearestPointOnWater : MonoBehaviour
{
    void Update()
    {
        // Find the nearest point on water.
        int waterMask = 1 << NavMesh.GetAreaFromName("water");
        NavMeshHit hit;
        if (NavMesh.SamplePosition(transform.position, out hit, 2.0f, waterMask))
        {
            Debug.DrawRay(hit.position, Vector3.up, Color.blue);
        }
    }
}
```

Additional resources: [Areas and Costs](https://docs.unity3d.com/Packages/com.unity.ai.navigation@2.0/manual/AreasAndCosts.html) to learn how to use different Area types.
