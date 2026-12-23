---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/EditorGUIUtility-singleLineHeight.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/EditorGUIUtility-singleLineHeight.html"
source_sha256: aa0d263acfec71ae356043bd0ee876d71dbab7666b603978dce9a0941cf1a49b
---

# [EditorGUIUtility](EditorGUIUtility.md).singleLineHeight

## Declaration

```csharp
public static float singleLineHeight;
```

### Description

Get the height used for a single Editor control such as a one-line EditorGUI.TextField or EditorGUI.Popup.

When creating your own multi-line controls, such as controls for custom classes with multiple fields, you can use [EditorGUILayout.GetControlRect](EditorGUILayout.GetControlRect.md) and pass in a height value that is a multiple of [EditorGUIUtility.singleLineHeight](EditorGUIUtility-singleLineHeight.md). This is advisable over hardcoding specific pixel values.
Additional resources: [EditorGUILayout.GetControlRect](EditorGUILayout.GetControlRect.md).
