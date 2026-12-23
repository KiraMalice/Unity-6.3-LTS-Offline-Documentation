---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/EditorGUI.LabelField.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/EditorGUI.LabelField.html"
source_sha256: 4cec806ca506b7a93719ed155f385028d23190f454b6e1d3e083e0f4d72af7b0
---

# [EditorGUI](EditorGUI.md).LabelField

## Declaration

```csharp
public static void LabelField(Rect position,
string label,
GUIStyle style = EditorStyles.label);
```

## Declaration

```csharp
public static void LabelField(Rect position,
GUIContent label,
GUIStyle style = EditorStyles.label);
```

## Declaration

```csharp
public static void LabelField(Rect position,
string label,
string label2,
GUIStyle style = EditorStyles.label);
```

## Declaration

```csharp
public static void LabelField(Rect position,
GUIContent label,
GUIContent label2,
GUIStyle style = EditorStyles.label);
```

### Parameters

| Parameter | Description |
| --- | --- |
| position | Rectangle on the screen to use for the label field. |
| label | Label in front of the label field. |
| label2 | The label to show to the right. |
| style | Style information (color, etc) for displaying the label. |

### Description

Makes a label field. (Useful for showing read-only info.)

![](../../StaticFiles/ScriptRefImages/EditorGUILabelField.png)
  
*Shows a label in an editor window with the seconds since the editor started.*

```csharp
// Shows a label in the editor with the seconds since the editor started

using UnityEditor;
using UnityEngine;
using System.Collections;

//Select the dependencies of the found GameObject
public class EditorGUIObjectField : EditorWindow
{
    [MenuItem("Examples/EditorGUI Label Usage")]
    static void Init()
    {
        UnityEditor.EditorWindow window = GetWindow(typeof(EditorGUIObjectField));
        window.Show();
    }

    void OnGUI()
    {
        EditorGUI.LabelField(new Rect(3, 3, position.width, 20),
            "Time since start: ",
            EditorApplication.timeSinceStartup.ToString());
        this.Repaint();
    }
}
```
