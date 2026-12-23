---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/EditorGUI.ToggleLeft.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/EditorGUI.ToggleLeft.html"
source_sha256: 943d2e96304160012ee5d4637a5a1cc3537414c500fc12e812fd7f2d88dbf3ba
---

# [EditorGUI](EditorGUI.md).ToggleLeft

## Declaration

```csharp
public static bool ToggleLeft(Rect position,
string label,
bool value,
GUIStyle labelStyle = EditorStyles.label);
```

## Declaration

```csharp
public static bool ToggleLeft(Rect position,
GUIContent label,
bool value,
GUIStyle labelStyle = EditorStyles.label);
```

### Parameters

| Parameter | Description |
| --- | --- |
| position | Rectangle on the screen to use for the toggle. |
| label | Label to display next to the toggle. |
| value | The value to edit. |
| labelStyle | Optional [GUIStyle](GUIStyle.md) to use for the label. |

### Returns

**bool**
The value set by the user.

### Description

Makes a toggle field where the toggle is to the left and the label immediately to the right of it.

[EditorGUI.ToggleLeft](EditorGUI.ToggleLeft.md) is similar to [GUI.Toggle](GUI.Toggle.md) but respects the [EditorGUI.showMixedValue](EditorGUI-showMixedValue.md) property and handles keyboard focus consistent with other Editor controls.
