---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/DecoratorDrawer.CanCacheInspectorGUI.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/DecoratorDrawer.CanCacheInspectorGUI.html"
source_sha256: c5c192a1783b25d65fd4bcefc184531b517c0c19822c361d9e081e4018951381
---

**Method group is Obsolete**

# [DecoratorDrawer](DecoratorDrawer.md).CanCacheInspectorGUI

## Declaration

```csharp
Obsolete 


public bool CanCacheInspectorGUI();
```

### Returns

**bool**
Whether the inspector GUI for your decorator can be cached.

### Description

Override this method to determine whether the inspector GUI for your decorator can be cached.

The default is true.
If your UI is only using [EditorGUI](EditorGUI.md) controls, it is cacheable.
If you're using [Handles](Handles.md), [GL](GL.md), or some other method to draw directly into your rect, then you should override this method and return false when your property is visible.
