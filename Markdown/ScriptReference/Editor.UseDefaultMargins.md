---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Editor.UseDefaultMargins.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Editor.UseDefaultMargins.html"
source_sha256: 365a4c9d62567ed6b6863a7fd9581a5d77c3ec75f87dd7a23715530b09f86268
---

# [Editor](Editor.md).UseDefaultMargins

## Declaration

```csharp
public bool UseDefaultMargins();
```

### Description

Override this method in subclasses to return false if you don't want default margins.

By default, content in the Inspector has a large left margin and a small right margin. This is because the entire [Editor.OnInspectorGUI](Editor.OnInspectorGUI.md) callback is wrapped in a vertical group with the [EditorStyles.inspectorDefaultMargins](EditorStyles-inspectorDefaultMargins.md) style. For a consistent look, these default margins should be used for most GUI with regular controls.  
  
However, some special GUI elements may benefit from occupying the full width of the Inspector, with only a small margin in both sides. To disable the default margins, override the [Editor.UseDefaultMargins](Editor.UseDefaultMargins.md) method in your custom Editor and make it return false. Then you can wrap your GUI content inside a vertical groups to your liking. For example, you can wrap some of the GUI inside a vertical group with the [EditorStyles.inspectorFullWidthMargins](EditorStyles-inspectorFullWidthMargins.md) style and wrap other parts of the GUI inside a vertical group with the [EditorStyles.inspectorDefaultMargins](EditorStyles-inspectorDefaultMargins.md) style.  
  
Additional resources: [EditorGUILayout.BeginVertical](EditorGUILayout.BeginVertical.md), [EditorGUILayout.EndVertical](EditorGUILayout.EndVertical.md), [EditorStyles.inspectorDefaultMargins](EditorStyles-inspectorDefaultMargins.md), [EditorStyles.inspectorFullWidthMargins](EditorStyles-inspectorFullWidthMargins.md).
