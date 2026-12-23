---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/EditorGUILayout.SelectableLabel.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/EditorGUILayout.SelectableLabel.html"
source_sha256: d0e01903c0f0e2f1e90eb9840f19f9e7981ceaad20bf8859e5770e695d732943
---

# [EditorGUILayout](EditorGUILayout.md).SelectableLabel

## Declaration

```csharp
public static void SelectableLabel(string text,
params GUILayoutOption[] options);
```

## Declaration

```csharp
public static void SelectableLabel(string text,
GUIStyle style,
params GUILayoutOption[] options);
```

### Parameters

| Parameter | Description |
| --- | --- |
| text | The text to show. |
| style | Optional [GUIStyle](GUIStyle.md). |
| options | An optional list of layout options that specify extra layout properties. Any values passed in here will override settings defined by the `style`.  Additional resources: [GUILayout.Width](GUILayout.Width.md), [GUILayout.Height](GUILayout.Height.md), [GUILayout.MinWidth](GUILayout.MinWidth.md), [GUILayout.MaxWidth](GUILayout.MaxWidth.md), [GUILayout.MinHeight](GUILayout.MinHeight.md), [GUILayout.MaxHeight](GUILayout.MaxHeight.md), [GUILayout.ExpandWidth](GUILayout.ExpandWidth.md), [GUILayout.ExpandHeight](GUILayout.ExpandHeight.md). |

### Description

Make a selectable label field. (Useful for showing read-only info that can be copy-pasted.)
