---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/MaterialEditor.GetDefaultPropertyHeight.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/MaterialEditor.GetDefaultPropertyHeight.html"
source_sha256: 35dbabaabb92e4d9988fb27ac57673d2641725636c3aa67d984ad329377c75d0
---

# [MaterialEditor](MaterialEditor.md).GetDefaultPropertyHeight

## Declaration

```csharp
public static float GetDefaultPropertyHeight(MaterialProperty prop);
```

### Description

Calculate height needed for the property, ignoring custom drawers.

This is similar to [GetPropertyHeight](MaterialEditor.GetPropertyHeight.md), except it ignores any custom [MaterialPropertyDrawer](MaterialPropertyDrawer.md) objects.
