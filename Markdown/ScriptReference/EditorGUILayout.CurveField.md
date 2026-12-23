---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/EditorGUILayout.CurveField.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/EditorGUILayout.CurveField.html"
source_sha256: ae48627cae0b47efc6e72c168a521d5c8851af4bb36ed84a76f34943cb076937
---

# [EditorGUILayout](EditorGUILayout.md).CurveField

## Declaration

```csharp
public static AnimationCurve CurveField(AnimationCurve value,
params GUILayoutOption[] options);
```

## Declaration

```csharp
public static AnimationCurve CurveField(string label,
AnimationCurve value,
params GUILayoutOption[] options);
```

## Declaration

```csharp
public static AnimationCurve CurveField(GUIContent label,
AnimationCurve value,
params GUILayoutOption[] options);
```

## Declaration

```csharp
public static AnimationCurve CurveField(AnimationCurve value,
Color color,
Rect ranges,
params GUILayoutOption[] options);
```

## Declaration

```csharp
public static AnimationCurve CurveField(string label,
AnimationCurve value,
Color color,
Rect ranges,
params GUILayoutOption[] options);
```

## Declaration

```csharp
public static AnimationCurve CurveField(GUIContent label,
AnimationCurve value,
Color color,
Rect ranges,
params GUILayoutOption[] options);
```

### Parameters

| Parameter | Description |
| --- | --- |
| label | Optional label to display in front of the field. |
| value | The curve to edit. |
| color | The color to show the curve with. |
| ranges | Optional rectangle that the curve is restrained within. |
| options | An optional list of layout options that specify extra layout properties. Any values passed in here will override settings defined by the `style`.  Additional resources: [GUILayout.Width](GUILayout.Width.md), [GUILayout.Height](GUILayout.Height.md), [GUILayout.MinWidth](GUILayout.MinWidth.md), [GUILayout.MaxWidth](GUILayout.MaxWidth.md), [GUILayout.MinHeight](GUILayout.MinHeight.md), [GUILayout.MaxHeight](GUILayout.MaxHeight.md), [GUILayout.ExpandWidth](GUILayout.ExpandWidth.md), [GUILayout.ExpandHeight](GUILayout.ExpandHeight.md). |

### Returns

**AnimationCurve**
The curve edited by the user.

### Description

Make a field for editing an [AnimationCurve](AnimationCurve.md).

![](../../StaticFiles/ScriptRefImages/FollowCurve.png)
  
*Create an animation on the different axis and assign it to a GameObject.*

```csharp
using System.Collections;
using System.Collections.Generic;
using UnityEngine;
using UnityEditor;

public class FollowCurve : EditorWindow
{
    AnimationCurve curveX = AnimationCurve.Linear(0, 0, 10, 10);
    AnimationCurve curveY = AnimationCurve.Linear(0, 0, 10, 10);
    AnimationCurve curveZ = AnimationCurve.Linear(0, 0, 10, 10);

    [MenuItem("Examples/Create Curve For Object")]
    static void Init()
    {
        FollowCurve window = (FollowCurve)EditorWindow.GetWindow(typeof(FollowCurve));
        window.Show();
    }

    void OnGUI()
    {
        curveX = EditorGUILayout.CurveField("Animation on X", curveX);
        curveY = EditorGUILayout.CurveField("Animation on Y", curveY);
        curveZ = EditorGUILayout.CurveField("Animation on Z", curveZ);

        if (GUILayout.Button("Generate Curve"))
            AddCurveToSelectedGameObject();
    }

    void  AddCurveToSelectedGameObject()
    {
        if (Selection.activeGameObject)
        {
            FollowAnimationCurve comp =
                Selection.activeGameObject.AddComponent<FollowAnimationCurve>();

            comp.SetCurves(curveX, curveY, curveZ);
        }
        else
        {
            Debug.LogError("No Game Object selected for adding an animation curve");
        }
    }
}
```

And the script that works with the example:

```csharp
using UnityEngine;
using System.Collections;

public class FollowAnimationCurve : MonoBehaviour
{
    public AnimationCurve curveX;
    public AnimationCurve curveY;
    public AnimationCurve curveZ;

    public void SetCurves(AnimationCurve xC, AnimationCurve yC, AnimationCurve zC)
    {
        curveX = xC;
        curveY = yC;
        curveZ = zC;
    }

    void Update()
    {
        transform.position = new Vector3(curveX.Evaluate(Time.time), curveY.Evaluate(Time.time), curveZ.Evaluate(Time.time));
    }
}
```

---

## Declaration

```csharp
public static void CurveField(SerializedProperty property,
Color color,
Rect ranges,
params GUILayoutOption[] options);
```

## Declaration

```csharp
public static void CurveField(SerializedProperty property,
Color color,
Rect ranges,
GUIContent label,
params GUILayoutOption[] options);
```

### Parameters

| Parameter | Description |
| --- | --- |
| property | The curve to edit. |
| color | The color to show the curve with. |
| ranges | Optional rectangle that the curve is restrained within. |
| options | An optional list of layout options that specify extra layout properties. Any values passed in here will override settings defined by the `style`.  Additional resources: [GUILayout.Width](GUILayout.Width.md), [GUILayout.Height](GUILayout.Height.md), [GUILayout.MinWidth](GUILayout.MinWidth.md), [GUILayout.MaxWidth](GUILayout.MaxWidth.md), [GUILayout.MinHeight](GUILayout.MinHeight.md), [GUILayout.MaxHeight](GUILayout.MaxHeight.md), [GUILayout.ExpandWidth](GUILayout.ExpandWidth.md), [GUILayout.ExpandHeight](GUILayout.ExpandHeight.md). |
| label | Optional label to display in front of the field. Pass [[GUIContent.none] to hide the label. |

### Description

Make a field for editing an [AnimationCurve](AnimationCurve.md).
