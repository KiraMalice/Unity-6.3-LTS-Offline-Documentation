---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AI.NavMeshVisualizationSettings-showNavigation.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AI.NavMeshVisualizationSettings-showNavigation.html"
source_sha256: 61f3042eda44a769c650222028e55681b3ee984bd16e20db41eacdd9fe115b84
---

**Method group is Obsolete**

# [NavMeshVisualizationSettings](AI.NavMeshVisualizationSettings.md).showNavigation

## Declaration

```csharp
Obsolete 

public static int showNavigation;
```

### Description

A count of how many users requesting navigation debug graphics to be enabled.

If the value is positive, NavMesh debug graphics will be showed in the Scene view.
Typically usage is to increase this number when enabling an Editor used for visualizing a NavMesh component. And then decrease it when the editor is closed – e.g. OnDisable.
