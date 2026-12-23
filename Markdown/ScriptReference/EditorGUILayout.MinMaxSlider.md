---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/EditorGUILayout.MinMaxSlider.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/EditorGUILayout.MinMaxSlider.html"
source_sha256: 6a2f449da88cc30b9e202daab5e7696b1bdc363440a01354ee8919ebb7b195d8
---

# [EditorGUILayout](EditorGUILayout.md).MinMaxSlider

## Declaration

```csharp
public static void MinMaxSlider(ref float minValue,
ref float maxValue,
float minLimit,
float maxLimit,
params GUILayoutOption[] options);
```

## Declaration

```csharp
public static void MinMaxSlider(string label,
ref float minValue,
ref float maxValue,
float minLimit,
float maxLimit,
params GUILayoutOption[] options);
```

## Declaration

```csharp
public static void MinMaxSlider(GUIContent label,
ref float minValue,
ref float maxValue,
float minLimit,
float maxLimit,
params GUILayoutOption[] options);
```

### Parameters

| Parameter | Description |
| --- | --- |
| label | Optional label in front of the slider. |
| minValue | The lower value of the range the slider shows, passed by reference. |
| maxValue | The upper value at the range the slider shows, passed by reference. |
| minLimit | The limit at the left end of the slider. |
| maxLimit | The limit at the right end of the slider. |
| options | An optional list of layout options that specify extra layout properties. Any values passed in here will override settings defined by the `style`.  Additional resources: [GUILayout.Width](GUILayout.Width.md), [GUILayout.Height](GUILayout.Height.md), [GUILayout.MinWidth](GUILayout.MinWidth.md), [GUILayout.MaxWidth](GUILayout.MaxWidth.md), [GUILayout.MinHeight](GUILayout.MinHeight.md), [GUILayout.MaxHeight](GUILayout.MaxHeight.md), [GUILayout.ExpandWidth](GUILayout.ExpandWidth.md), [GUILayout.ExpandHeight](GUILayout.ExpandHeight.md). |

### Description

Make a special slider the user can use to specify a range between a min and a max.

![](../../StaticFiles/ScriptRefImages/EditorGUILayoutMinMaxSlider.png)
  
*Moves the selected object randomly betweeen the interval.*

```csharp
// Place the selected object randomly between the interval of the Min Max Slider
// in the X,Y,Z coords

using UnityEditor;
using UnityEngine;

public class ExampleClass : EditorWindow
{
    float minVal   = -10;
    float minLimit = -20;
    float maxVal   =  10;
    float maxLimit =  20;

    [MenuItem("Examples/Place Object Randomly")]
    static void Init()
    {
        ExampleClass window = (ExampleClass)GetWindow(typeof(ExampleClass));
        window.Show();
    }

    void OnGUI()
    {
        EditorGUILayout.LabelField("Min Val:", minVal.ToString());
        EditorGUILayout.LabelField("Max Val:", maxVal.ToString());
        EditorGUILayout.MinMaxSlider(ref minVal, ref maxVal, minLimit, maxLimit);
        if (GUILayout.Button("Move!"))
            PlaceRandomly();
    }

    void PlaceRandomly()
    {
        if (Selection.activeTransform)
            Selection.activeTransform.position =
                new Vector3(Random.Range(minVal, maxVal),
                    Random.Range(minVal, maxVal),
                    Random.Range(minVal, maxVal));
        else
            Debug.LogError("Select a GameObject to randomize its position.");
    }
}
```
