---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/EditorGUILayout.RectField.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/EditorGUILayout.RectField.html"
source_sha256: 314f545bab6d6000ba27735531c93cca0b806ee99f6e25b9a19f471dc0f5fdf2
---

# [EditorGUILayout](EditorGUILayout.md).RectField

## Declaration

```csharp
public static Rect RectField(Rect value,
params GUILayoutOption[] options);
```

## Declaration

```csharp
public static Rect RectField(string label,
Rect value,
params GUILayoutOption[] options);
```

## Declaration

```csharp
public static Rect RectField(GUIContent label,
Rect value,
params GUILayoutOption[] options);
```

### Parameters

| Parameter | Description |
| --- | --- |
| label | Label to display above the field. |
| value | The value to edit. |
| options | An optional list of layout options that specify extra layout properties. Any values passed in here will override settings defined by the `style`.  Additional resources: [GUILayout.Width](GUILayout.Width.md), [GUILayout.Height](GUILayout.Height.md), [GUILayout.MinWidth](GUILayout.MinWidth.md), [GUILayout.MaxWidth](GUILayout.MaxWidth.md), [GUILayout.MinHeight](GUILayout.MinHeight.md), [GUILayout.MaxHeight](GUILayout.MaxHeight.md), [GUILayout.ExpandWidth](GUILayout.ExpandWidth.md), [GUILayout.ExpandHeight](GUILayout.ExpandHeight.md). |

### Returns

**Rect**
The value entered by the user.

### Description

Make an X, Y, W & H field for entering a [Rect](Rect.md).

![](../../StaticFiles/ScriptRefImages/MoveResizeSelectedWindow2.png)  
*Capture the RectField sizes.*

```csharp
using UnityEditor;
using UnityEngine;

public class RectFieldExample : EditorWindow
{
    static Rect pos;

    [MenuItem("Examples/RectField Example")]
    static void rectFieldExample()
    {
        RectFieldExample window =
            EditorWindow.GetWindowWithRect<RectFieldExample>(new Rect(0, 0, 250, 100));
        window.Show();
    }

    void OnGUI()
    {
        EditorGUILayout.BeginVertical();
        pos =  EditorGUILayout.RectField("Internal input:", pos);

        EditorGUILayout.BeginHorizontal();
        GUILayout.FlexibleSpace();
        GUILayout.Label("x: " + (pos.x).ToString());
        GUILayout.FlexibleSpace();
        GUILayout.Label("y: " + (pos.y).ToString());
        GUILayout.FlexibleSpace();
        GUILayout.Label("w: " + (pos.width).ToString());
        GUILayout.FlexibleSpace();
        GUILayout.Label("h: " + (pos.height).ToString());
        GUILayout.FlexibleSpace();
        EditorGUILayout.EndHorizontal();
        EditorGUILayout.EndVertical();

        if (GUILayout.Button("Close"))
        {
            this.Close();
        }
    }
}
```
