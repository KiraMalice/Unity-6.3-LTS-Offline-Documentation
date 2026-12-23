---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/EditorStyles-inspectorFullWidthMargins.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/EditorStyles-inspectorFullWidthMargins.html"
source_sha256: 7a6d7bd0d6a37fa4014627184baab7d89b56371758d04b92e05dcf90770cc13c
---

# [EditorStyles](EditorStyles.md).inspectorFullWidthMargins

## Declaration

```csharp
public static GUIStyle inspectorFullWidthMargins;
```

### Description

Wrap content in a vertical group with this style to get full width margins in the Inspector.

By default, content in the Inspector has a large left margin and a small right margin. For a consistent look, these default margins should be used for most GUI with regular controls.  
  
However, some special GUI elements may benefit from occupying the full width of the Inspector, with only a small margin in both sides. To disable the default margins, override the [Editor.UseDefaultMargins](Editor.UseDefaultMargins.md) method in your custom Editor. Then you can wrap your GUI content inside a vertical groups to your liking. For example, you can wrap some of the GUI inside a vertical group with the [EditorStyles.inspectorFullWidthMargins](EditorStyles-inspectorFullWidthMargins.md) style and wrap other parts of the GUI inside a vertical group with the [EditorStyles.inspectorDefaultMargins](EditorStyles-inspectorDefaultMargins.md) style.  
  
Additional resources: [EditorGUILayout.BeginVertical](EditorGUILayout.BeginVertical.md), [EditorGUILayout.EndVertical](EditorGUILayout.EndVertical.md), [Editor.UseDefaultMargins](Editor.UseDefaultMargins.md), [EditorStyles.inspectorDefaultMargins](EditorStyles-inspectorDefaultMargins.md).
