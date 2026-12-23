---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/PropertyDrawer.CanCacheInspectorGUI.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/PropertyDrawer.CanCacheInspectorGUI.html"
source_sha256: b32b5eb7c11fe569f63d549f87ef829783c0fbc332fdc9611807054e297e4a20
---

**Method group is Obsolete**

# [PropertyDrawer](PropertyDrawer.md).CanCacheInspectorGUI

## Declaration

```csharp
Obsolete 


public bool CanCacheInspectorGUI(SerializedProperty property);
```

### Parameters

| Parameter | Description |
| --- | --- |
| property | The SerializedProperty to make the custom GUI for. |

### Returns

**bool**
Whether the drawer's UI can be cached.

### Description

Override this method to determine whether the inspector GUI for your property can be cached.

The default is true.
If your UI is only using [EditorGUI](EditorGUI.md) controls, it is cacheable.
If you're using [Handles](Handles.md), [GL](GL.md), or some other method to draw directly into your rect, then you should override this method and return false when your property is visible.
