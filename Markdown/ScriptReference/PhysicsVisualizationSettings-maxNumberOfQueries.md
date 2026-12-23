---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/PhysicsVisualizationSettings-maxNumberOfQueries.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/PhysicsVisualizationSettings-maxNumberOfQueries.html"
source_sha256: e218e6d201bbfb225da642d470f68970e505ca7465ed7ee4f69cff829df2b446
---

# [PhysicsVisualizationSettings](PhysicsVisualizationSettings.md).maxNumberOfQueries

## Declaration

```csharp
public static int maxNumberOfQueries;
```

### Description

The maximum number of queries that the [PhysicsDebugWindow](PhysicsDebugWindow.md) will visualize at one given time.

[PhysicsDebugWindow](PhysicsDebugWindow.md) takes the [PhysicsVisualizationSettings](PhysicsVisualizationSettings.md) filtering settings into account before appending a query to the visualization list and therefore will prevent filtered out queries from increasing the total number of queries.
