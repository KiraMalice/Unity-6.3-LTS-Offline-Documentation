---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/EditorGUI.MinMaxSlider.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/EditorGUI.MinMaxSlider.html"
source_sha256: f7c6229a00b2c426f74b2c1544fbd93db61910bc26e4fe4493ae006aeb1aafae
---

# [EditorGUI](EditorGUI.md).MinMaxSlider

## Declaration

```csharp
Obsolete 


public static void MinMaxSlider(GUIContent label,
Rect position,
ref float minValue,
ref float maxValue,
float minLimit,
float maxLimit);
```

## Declaration

```csharp
public static void MinMaxSlider(Rect position,
ref float minValue,
ref float maxValue,
float minLimit,
float maxLimit);
```

## Declaration

```csharp
public static void MinMaxSlider(Rect position,
string label,
ref float minValue,
ref float maxValue,
float minLimit,
float maxLimit);
```

## Declaration

```csharp
public static void MinMaxSlider(Rect position,
GUIContent label,
ref float minValue,
ref float maxValue,
float minLimit,
float maxLimit);
```

### Parameters

| Parameter | Description |
| --- | --- |
| position | Rectangle on the screen to use for the slider. |
| label | Optional label in front of the slider. |
| minValue | The lower value of the range the slider shows, passed by reference. |
| maxValue | The upper value at the range the slider shows, passed by reference. |
| minLimit | The limit at the left end of the slider. |
| maxLimit | The limit at the right end of the slider. |

### Description

Makes a special slider the user can use to specify a range between a min and a max.

![](../../StaticFiles/ScriptRefImages/EditorGUIMinMaxSlider.png)
  
*MinMax Slider in an Editor Window.*

```csharp
using UnityEngine;
using UnityEditor;


// Place the selected object randomly between the interval of the Min Max Slider
// in the X,Y,Z coords

class EditorGUIMinMaxSlider : EditorWindow
{
    float minVal = -10;
    float minLimit = -20;
    float maxVal = 10;
    float maxLimit = 20;

    [MenuItem("Examples/Editor GUI Move Object Randomly")]
    static void Init()
    {
        var window = GetWindow<EditorGUIMinMaxSlider>();
        window.Show();
    }

    void OnGUI()
    {
        EditorGUI.MinMaxSlider(
            new Rect(0, 0, position.width, 20),
            new GUIContent("Random range:"),
            ref minVal, ref maxVal,
            minLimit, maxLimit);
        if (GUI.Button(new Rect(0, 25, position.width, position.height - 25), "Randomize!"))
        {
            PlaceRandomly();
        }
    }

    void PlaceRandomly()
    {
        if (Selection.activeTransform)
        {
            Selection.activeTransform.position =
                new Vector3(
                    Random.Range(minVal, maxVal),
                    Random.Range(minVal, maxVal),
                    Random.Range(minVal, maxVal)
                );
        }
        else
        {
            Debug.LogError("Select a GameObject to randomize its position.");
        }
    }
}
```
