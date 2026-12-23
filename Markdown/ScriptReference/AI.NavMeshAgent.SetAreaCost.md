---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AI.NavMeshAgent.SetAreaCost.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AI.NavMeshAgent.SetAreaCost.html"
source_sha256: f2dc9c8fa402a8f044adc635f9404bb6c17b7f7ed7dd65bc818023ae577d40a7
---

# [NavMeshAgent](AI.NavMeshAgent.md).SetAreaCost

## Declaration

```csharp
public void SetAreaCost(int areaIndex,
float areaCost);
```

### Parameters

| Parameter | Description |
| --- | --- |
| areaIndex | Area cost. |
| areaCost | New cost for the specified area index. |

### Description

Sets the cost for traversing over areas of the area type.

If you enable or disable the agent then the cost will be reset to the default layer cost.
