---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/EditorGUI.HandlePrefixLabel.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/EditorGUI.HandlePrefixLabel.html"
source_sha256: 5cbec7c215e6f2a2ae18d92c3d3999cbe787c6d562718eba88f67c7c98a382da
---

# [EditorGUI](EditorGUI.md).HandlePrefixLabel

## Declaration

```csharp
public static void HandlePrefixLabel(Rect totalPosition,
Rect labelPosition,
GUIContent label,
int id = 0,
GUIStyle style = EditorStyles.label);
```

### Parameters

| Parameter | Description |
| --- | --- |
| totalPosition | Rectangle on the screen to use in total for both the label and the control. |
| labelPosition | Rectangle on the screen to use for the label. |
| label | Label to show for the control. |
| id | The unique ID of the control. If none specified, the ID of the following control is used. |
| style | Optional [GUIStyle](GUIStyle.md) to use for the label. |

### Description

Makes a label for some control.

HandlePrefixLabel is like PrefixLabel but allows custom control over the label position by supplying its [Rect](Rect.md) explicitly. PrefixLabel or HandlePrefixLabel should be used when creating a control with a connected label. It ensures that when the label is clicked, the control will get keyboard focus. For this reason it is important that the same ID is supplied to PrefixLabel or HandlePrefixLabel as to the control itself. It is also possible to not supply a Control ID, in which case the one from the immediately following control is automatically used.
