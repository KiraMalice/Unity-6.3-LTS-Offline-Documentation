---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/PhysicsVisualizationSettings.GetQueryFilterState.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/PhysicsVisualizationSettings.GetQueryFilterState.html"
source_sha256: 6f1b4d8b8b688c41a56e711e6d9005570c711bce01d416b08c133d8ebbba1482
---

# [PhysicsVisualizationSettings](PhysicsVisualizationSettings.md).GetQueryFilterState

## Declaration

```csharp
public static bool GetQueryFilterState(PhysicsVisualizationSettings.QueryFilter filter);
```

### Parameters

| Parameter | Description |
| --- | --- |
| filter | The [QueryFilter](PhysicsVisualizationSettings.QueryFilter.md) flags that should be checked. |

### Returns

**bool**
Wheter all the flags specified by the `filter` are set to true.

### Description

Gets the query filtering state of [PhysicsVisualizationSettings](PhysicsVisualizationSettings.md)

Checks and returns whether all the flags specified by the `filter` are set to true.
