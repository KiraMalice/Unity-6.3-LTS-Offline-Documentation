---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/EditorGUI.SelectableLabel.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/EditorGUI.SelectableLabel.html"
source_sha256: 42dbc812748933ceb3b0b5eecc2b9e4322acd177a25030545e65715a72d87ab4
---

# [EditorGUI](EditorGUI.md).SelectableLabel

## Declaration

```csharp
public static void SelectableLabel(Rect position,
string text,
GUIStyle style = EditorStyles.label);
```

### Parameters

| Parameter | Description |
| --- | --- |
| position | Rectangle on the screen to use for the label. |
| text | The text to show. |
| style | Optional [GUIStyle](GUIStyle.md). |

### Description

Makes a selectable label field. (Useful for showing read-only info that can be copy-pasted.)
