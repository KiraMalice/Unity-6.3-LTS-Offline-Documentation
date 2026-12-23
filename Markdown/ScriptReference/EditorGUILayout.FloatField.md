---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/EditorGUILayout.FloatField.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/EditorGUILayout.FloatField.html"
source_sha256: fe13ba857307d413764a6005bfe817a06886d7863eaf65980006798fb63af238
---

# [EditorGUILayout](EditorGUILayout.md).FloatField

## Declaration

```csharp
public static float FloatField(float value,
params GUILayoutOption[] options);
```

## Declaration

```csharp
public static float FloatField(float value,
GUIStyle style,
params GUILayoutOption[] options);
```

## Declaration

```csharp
public static float FloatField(string label,
float value,
params GUILayoutOption[] options);
```

## Declaration

```csharp
public static float FloatField(string label,
float value,
GUIStyle style,
params GUILayoutOption[] options);
```

## Declaration

```csharp
public static float FloatField(GUIContent label,
float value,
params GUILayoutOption[] options);
```

## Declaration

```csharp
public static float FloatField(GUIContent label,
float value,
GUIStyle style,
params GUILayoutOption[] options);
```

### Parameters

| Parameter | Description |
| --- | --- |
| label | Optional label to display in front of the float field. |
| value | The value to edit. |
| style | Optional [GUIStyle](GUIStyle.md). |
| options | An optional list of layout options that specify extra layout properties. Any values passed in here will override settings defined by the `style`.  Additional resources: [GUILayout.Width](GUILayout.Width.md), [GUILayout.Height](GUILayout.Height.md), [GUILayout.MinWidth](GUILayout.MinWidth.md), [GUILayout.MaxWidth](GUILayout.MaxWidth.md), [GUILayout.MinHeight](GUILayout.MinHeight.md), [GUILayout.MaxHeight](GUILayout.MaxHeight.md), [GUILayout.ExpandWidth](GUILayout.ExpandWidth.md), [GUILayout.ExpandHeight](GUILayout.ExpandHeight.md). |

### Returns

**float**
The value entered by the user.

### Description

Make a text field for entering float values.

![](../../StaticFiles/ScriptRefImages/EditorGUILayoutFloatField.png)
  
*Multiply the scale of the selected GameObject.*

```csharp
using UnityEngine;
using UnityEditor;

// Editor Script that multiplies the scale of the current selected GameObject

public class FloatFieldExample : EditorWindow
{
    float sizeMultiplier = 1.0f;

    [MenuItem("Examples/Scale selected Object")]
    static void Init()
    {
        var window = (FloatFieldExample)GetWindow(typeof(FloatFieldExample));
        window.Show();
    }

    void OnGUI()
    {
        sizeMultiplier = EditorGUILayout.FloatField("Increase scale by:", sizeMultiplier);

        if (GUILayout.Button("Scale"))
        {
            if (!Selection.activeGameObject)
            {
                Debug.Log("Select a GameObject first");
                return;
            }

            Selection.activeTransform.localScale =
                Selection.activeTransform.localScale * sizeMultiplier;
        }
    }
}
```
