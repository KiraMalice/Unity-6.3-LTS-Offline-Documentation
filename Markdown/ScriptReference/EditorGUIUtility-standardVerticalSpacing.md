---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/EditorGUIUtility-standardVerticalSpacing.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/EditorGUIUtility-standardVerticalSpacing.html"
source_sha256: b5a936b52fd3ed92c8e52e30d6bd8024f717869331d36344124f7349d583cc9e
---

# [EditorGUIUtility](EditorGUIUtility.md).standardVerticalSpacing

## Declaration

```csharp
public static float standardVerticalSpacing;
```

### Description

Get the height used by default for vertical spacing between controls.

When creating GUI without GUILayout, such as is for instance required by [PropertyDrawer](PropertyDrawer.md)s, and you need to place several controls under each other, you can use standardVerticalSpacing to ensure there's the proper standard spacing between the controls. This is advisable over hardcoding specific pixel values.
Additional resources: [EditorGUILayout.GetControlRect](EditorGUILayout.GetControlRect.md).
