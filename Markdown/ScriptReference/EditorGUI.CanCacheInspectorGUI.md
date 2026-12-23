---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/EditorGUI.CanCacheInspectorGUI.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/EditorGUI.CanCacheInspectorGUI.html"
source_sha256: e76d37bcaba33dad0d51dd2ca527933072ed7663e3d4ae3874f82ba059abf719
---

**Method group is Obsolete**

# [EditorGUI](EditorGUI.md).CanCacheInspectorGUI

## Declaration

```csharp
Obsolete 


public static bool CanCacheInspectorGUI(SerializedProperty property);
```

### Parameters

| Parameter | Description |
| --- | --- |
| property | The [SerializedProperty](SerializedProperty.md) in question. |

### Returns

**bool**
Whether the property's inspector GUI can be cached.

### Description

Get whether a [SerializedProperty](SerializedProperty.md)'s inspector GUI can be cached.

For builtin EditorGUI controls, this is always true.
If the property has a custom PropertyDrawer, the function will return the cacheability value returned by that drawer.
