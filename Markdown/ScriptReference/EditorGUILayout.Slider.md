---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/EditorGUILayout.Slider.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/EditorGUILayout.Slider.html"
source_sha256: eaab6c1c9c6dfcd2a8caffeb30044816f0303a4621da6a5a26ace123cb0541ce
---

# [EditorGUILayout](EditorGUILayout.md).Slider

## Declaration

```csharp
public static float Slider(float value,
float leftValue,
float rightValue,
params GUILayoutOption[] options);
```

## Declaration

```csharp
public static float Slider(string label,
float value,
float leftValue,
float rightValue,
params GUILayoutOption[] options);
```

## Declaration

```csharp
public static float Slider(GUIContent label,
float value,
float leftValue,
float rightValue,
params GUILayoutOption[] options);
```

### Parameters

| Parameter | Description |
| --- | --- |
| label | Optional label in front of the slider. |
| value | The value the slider shows. This determines the position of the draggable thumb. |
| leftValue | The value at the left end of the slider. |
| rightValue | The value at the right end of the slider. |
| options | An optional list of layout options that specify extra layout properties. Any values passed in here will override settings defined by the `style`.  Additional resources: [GUILayout.Width](GUILayout.Width.md), [GUILayout.Height](GUILayout.Height.md), [GUILayout.MinWidth](GUILayout.MinWidth.md), [GUILayout.MaxWidth](GUILayout.MaxWidth.md), [GUILayout.MinHeight](GUILayout.MinHeight.md), [GUILayout.MaxHeight](GUILayout.MaxHeight.md), [GUILayout.ExpandWidth](GUILayout.ExpandWidth.md), [GUILayout.ExpandHeight](GUILayout.ExpandHeight.md). |

### Returns

**float**
The value that has been set by the user.

### Description

Make a slider the user can drag to change a value between a min and a max.

![](../../StaticFiles/ScriptRefImages/EditorGUILayoutSlider.png)
  
*Scale the selected object between a range.*

```csharp
// Editor script that lets you scale the selected GameObject between 1 and 100

using UnityEditor;
using UnityEngine;

public class EditorGUILayoutSlider : EditorWindow
{
    static float scale = 0.0f;

    [MenuItem("Examples/Editor GUILayout Slider usage")]
    static void Init()
    {
        EditorWindow window = GetWindow(typeof(EditorGUILayoutSlider));
        window.Show();
    }

    void OnGUI()
    {
        scale = EditorGUILayout.Slider(scale, 1, 100);
    }

    void OnInspectorUpdate()
    {
        if (Selection.activeTransform)
            Selection.activeTransform.localScale = new Vector3(scale, scale, scale);
    }
}
```

---

## Declaration

```csharp
public static void Slider(SerializedProperty property,
float leftValue,
float rightValue,
params GUILayoutOption[] options);
```

## Declaration

```csharp
public static void Slider(SerializedProperty property,
float leftValue,
float rightValue,
string label,
params GUILayoutOption[] options);
```

## Declaration

```csharp
public static void Slider(SerializedProperty property,
float leftValue,
float rightValue,
GUIContent label,
params GUILayoutOption[] options);
```

### Parameters

| Parameter | Description |
| --- | --- |
| label | Optional label in front of the slider. |
| property | The value the slider shows. This determines the position of the draggable thumb. |
| leftValue | The value at the left end of the slider. |
| rightValue | The value at the right end of the slider. |
| options | An optional list of layout options that specify extra layout properties. Any values passed in here will override settings defined by the `style`.  Additional resources: [GUILayout.Width](GUILayout.Width.md), [GUILayout.Height](GUILayout.Height.md), [GUILayout.MinWidth](GUILayout.MinWidth.md), [GUILayout.MaxWidth](GUILayout.MaxWidth.md), [GUILayout.MinHeight](GUILayout.MinHeight.md), [GUILayout.MaxHeight](GUILayout.MaxHeight.md), [GUILayout.ExpandWidth](GUILayout.ExpandWidth.md), [GUILayout.ExpandHeight](GUILayout.ExpandHeight.md). |

### Description

Make a slider the user can drag to change a value between a min and a max.
