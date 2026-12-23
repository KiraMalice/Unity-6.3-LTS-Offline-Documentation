---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/EditorGUILayout.ToggleLeft.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/EditorGUILayout.ToggleLeft.html"
source_sha256: 76f0386825e468611f986aecbaf03a54b3cfc8ab669d5b513927fcff5a783f57
---

# [EditorGUILayout](EditorGUILayout.md).ToggleLeft

## Declaration

```csharp
public static bool ToggleLeft(string label,
bool value,
params GUILayoutOption[] options);
```

## Declaration

```csharp
public static bool ToggleLeft(GUIContent label,
bool value,
params GUILayoutOption[] options);
```

## Declaration

```csharp
public static bool ToggleLeft(string label,
bool value,
GUIStyle labelStyle,
params GUILayoutOption[] options);
```

## Declaration

```csharp
public static bool ToggleLeft(GUIContent label,
bool value,
GUIStyle labelStyle,
params GUILayoutOption[] options);
```

### Parameters

| Parameter | Description |
| --- | --- |
| label | Label to display next to the toggle. |
| value | The value to edit. |
| labelStyle | Optional [GUIStyle](GUIStyle.md) to use for the label. |
| options | An optional list of layout options that specify extra layout properties. Any values passed in here will override settings defined by the `style`.  Additional resources: [GUILayout.Width](GUILayout.Width.md), [GUILayout.Height](GUILayout.Height.md), [GUILayout.MinWidth](GUILayout.MinWidth.md), [GUILayout.MaxWidth](GUILayout.MaxWidth.md), [GUILayout.MinHeight](GUILayout.MinHeight.md), [GUILayout.MaxHeight](GUILayout.MaxHeight.md), [GUILayout.ExpandWidth](GUILayout.ExpandWidth.md), [GUILayout.ExpandHeight](GUILayout.ExpandHeight.md). |

### Description

Make a toggle field where the toggle is to the left and the label immediately to the right of it.

[EditorGUILayout.ToggleLeft](EditorGUILayout.ToggleLeft.md) is similar to [GUILayout.Toggle](GUILayout.Toggle.md) but
respects the [EditorGUI.showMixedValue](EditorGUI-showMixedValue.md) property and handles keyboard focus
consistent with other Editor controls. [EditorGUILayout.ToggleLeft](EditorGUILayout.ToggleLeft.md) has
the label close and to the left of the toggle. (The [EditorGUILayout.Toggle](EditorGUILayout.Toggle.md) has the
opposite with the label at a distance from the toggle and to the right.)

![](../../StaticFiles/ScriptRefImages/EditorGUILayoutToggleLeft.png)
  
*Show a button if the toggle control is selected.*

```csharp
// Creates a new menu in the Editor called "Examples" with a new menu item called "ToggleLeft example"

using UnityEngine;
using UnityEditor;

public class Example : EditorWindow
{
    bool showBtn = true;

    [MenuItem("Examples/ToggleLeft example")]
    static void Init()
    {
        Example window = (Example)EditorWindow.GetWindow(typeof(Example), true, "ToggleLeft example");
        window.Show();
    }

    void OnGUI()
    {
        showBtn = EditorGUILayout.ToggleLeft("Show Button", showBtn);
        if (showBtn)
        {
            if (GUILayout.Button("Close"))
            {
                this.Close();
            }
        }
    }
}
```
