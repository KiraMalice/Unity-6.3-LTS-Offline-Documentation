---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AI.NavMeshAgent.SetLayerCost.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AI.NavMeshAgent.SetLayerCost.html"
source_sha256: 07df8132f2cb1be97554da7c519ef7741887b44a9e50b6727326d9da21674a59
---

**Method group is Obsolete**

# [NavMeshAgent](AI.NavMeshAgent.md).SetLayerCost

## Declaration

```csharp
Obsolete 


public void SetLayerCost(int layer,
float cost);
```

### Parameters

| Parameter | Description |
| --- | --- |
| layer | Layer index. |
| cost | New cost for the specified layer. |

### Description

Sets the cost for traversing over geometry of the layer type.

If you enable or disable the agent then the cost will be reset to the default layer cost.
