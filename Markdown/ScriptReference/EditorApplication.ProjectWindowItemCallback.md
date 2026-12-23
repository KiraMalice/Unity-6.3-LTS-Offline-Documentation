---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/EditorApplication.ProjectWindowItemCallback.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/EditorApplication.ProjectWindowItemCallback.html"
source_sha256: 2d3e94eff6f45cc57d54609074c510d8b397d05aa8ba462a8f1d51be858fa7ee
---

# [EditorApplication](EditorApplication.md).ProjectWindowItemCallback

## Declaration

```csharp
public delegate void ProjectWindowItemCallback(string guid,
Rect selectionRect);
```

### Description

Delegate to be called for every visible list item in the ProjectWindow on every OnGUI event. Use this if you if you want to extend the functionality of the Project window. For example, to display information or tools relating to the assets that are visible.

Additional resources: [ProjectWindowItemInstanceCallback](EditorApplication.ProjectWindowItemInstanceCallback.md), [EditorApplication.projectWindowItemOnGUI](EditorApplication-projectWindowItemOnGUI.md).
