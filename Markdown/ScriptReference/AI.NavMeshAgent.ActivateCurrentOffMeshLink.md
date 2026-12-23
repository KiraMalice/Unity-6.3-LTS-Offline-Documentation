---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AI.NavMeshAgent.ActivateCurrentOffMeshLink.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AI.NavMeshAgent.ActivateCurrentOffMeshLink.html"
source_sha256: 64c7e44af490260bd618f3a634933fc1d7fd18af5136f217fff604648834c9b0
---

# [NavMeshAgent](AI.NavMeshAgent.md).ActivateCurrentOffMeshLink

## Declaration

```csharp
public void ActivateCurrentOffMeshLink(bool activated);
```

### Parameters

| Parameter | Description |
| --- | --- |
| activated | Is the link activated? |

### Description

Enables or disables the current off-mesh link.

This function activates or deactivates the off-mesh link
where the agent is currently waiting. This is useful for
granting access to newly discovered areas of the game world or
simulating the creation or removal of an obstacle to an area.

```csharp
using UnityEngine;
using UnityEngine.AI;
using System.Collections;

public class ExampleClass : MonoBehaviour
{
    private NavMeshAgent agent;
    void Start() {
        agent = GetComponent<NavMeshAgent>();
    }
    void OpenDiscoveredArea(Hashtable areasDiscovered) {
        if (agent.isOnOffMeshLink)
            if (areasDiscovered.ContainsKey(agent.currentOffMeshLinkData.offMeshLink.name))
                agent.ActivateCurrentOffMeshLink(true);
    }
}
```
