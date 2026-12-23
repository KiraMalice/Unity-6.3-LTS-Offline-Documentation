---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/EditorApplication.HierarchyWindowItemCallback.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/EditorApplication.HierarchyWindowItemCallback.html"
source_sha256: a949d9b7a2769a8502445233e2cda30458d45246e11a720173529e07151dd8e9
---

# [EditorApplication](EditorApplication.md).HierarchyWindowItemCallback

## Declaration

```csharp
public delegate void HierarchyWindowItemCallback(int instanceID,
Rect selectionRect);
```

### Description

Delegate to be called for every visible list item in the HierarchyWindow on every OnGUI event.

Additional resources: [EditorApplication.hierarchyWindowItemOnGUI](EditorApplication-hierarchyWindowItemOnGUI.md).
