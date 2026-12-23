---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/EditorGUI.FloatField.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/EditorGUI.FloatField.html"
source_sha256: 8146893ae0d90064d80018e6a18cd53897b5f92af63aebf00d19793e01001952
---

# [EditorGUI](EditorGUI.md).FloatField

## Declaration

```csharp
public static float FloatField(Rect position,
float value,
GUIStyle style = EditorStyles.numberField);
```

## Declaration

```csharp
public static float FloatField(Rect position,
string label,
float value,
GUIStyle style = EditorStyles.numberField);
```

## Declaration

```csharp
public static float FloatField(Rect position,
GUIContent label,
float value,
GUIStyle style = EditorStyles.numberField);
```

### Parameters

| Parameter | Description |
| --- | --- |
| position | Rectangle on the screen to use for the float field. |
| label | Optional label to display in front of the float field. |
| value | The value to edit. |
| style | Optional [GUIStyle](GUIStyle.md). |

### Returns

**float**
The value entered by the user.

### Description

Makes a text field for entering floats.

![](../../StaticFiles/ScriptRefImages/EditorGUIFloatField.png)
  
*Float Field in an Editor Window.*

```csharp
using UnityEngine;
using UnityEditor;

public class EditorGUIFloatField : EditorWindow
{
    float sizeMultiplier = 1;

    [MenuItem("Examples/Scale selected Object")]
    static void Init()
    {
        var window = GetWindow<EditorGUIFloatField>();
        window.position = new Rect(0, 0, 210, 30);
        window.Show();
    }

    void OnGUI()
    {
        sizeMultiplier = EditorGUI.FloatField(new Rect(3, 3, 150, 20),
            "Increase scale by:",
            sizeMultiplier);

        if (GUI.Button(new Rect(160, 3, 45, 20), "Scale!"))
        {
            Selection.activeTransform.localScale = Selection.activeTransform.localScale * sizeMultiplier;
        }
    }
}
```
