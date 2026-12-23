---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/EditorApplication.ProjectWindowItemInstanceCallback.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/EditorApplication.ProjectWindowItemInstanceCallback.html"
source_sha256: e8e0259629bc1a7a542098dbdfdc58d0785fb9c6f8fcf22dabde1c28621e7b16
---

# [EditorApplication](EditorApplication.md).ProjectWindowItemInstanceCallback

## Declaration

```csharp
public delegate void ProjectWindowItemInstanceCallback(int instanceID,
Rect selectionRect);
```

### Description

Delegate to be called for every visible list item in the ProjectWindow on every OnGUI event. Use this if you if you want to extend the functionality of the Project window. For example, to display information or tools relating to the assets or sub-assets that are visible.

Additional resources: [ProjectWindowItemCallback](EditorApplication.ProjectWindowItemCallback.md), [EditorApplication.projectWindowItemInstanceOnGUI](EditorApplication-projectWindowItemInstanceOnGUI.md).
