---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.SortingGroup.UpdateAllSortingGroups.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.SortingGroup.UpdateAllSortingGroups.html"
source_sha256: 30282e407aee698d0d1c845dd8b25437ec03f79e5c46f461509ed9c2c969596a
---

# [SortingGroup](Rendering.SortingGroup.md).UpdateAllSortingGroups

## Declaration

```csharp
public static void UpdateAllSortingGroups();
```

### Description

Updates all Sorting Group immediately.

This will update the sorting order for the Renderers under each active Sorting Group immediately, instead of waiting for the next LateUpdate to update the Sorting Group.
