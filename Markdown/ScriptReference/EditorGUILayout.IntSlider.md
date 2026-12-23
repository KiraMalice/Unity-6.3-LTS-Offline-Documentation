---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/EditorGUILayout.IntSlider.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/EditorGUILayout.IntSlider.html"
source_sha256: 7940d6b7140362697827e951119561a66416f800ee042e5c27ef6d423c4a173d
---

# [EditorGUILayout](EditorGUILayout.md).IntSlider

## Declaration

```csharp
public static int IntSlider(int value,
int leftValue,
int rightValue,
params GUILayoutOption[] options);
```

## Declaration

```csharp
public static int IntSlider(string label,
int value,
int leftValue,
int rightValue,
params GUILayoutOption[] options);
```

## Declaration

```csharp
public static int IntSlider(GUIContent label,
int value,
int leftValue,
int rightValue,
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

**int**
The value that has been set by the user.

### Description

Make a slider the user can drag to change an integer value between a min and a max.

![](../../StaticFiles/ScriptRefImages/EditorGUILayoutIntSlider.png)
  
*Create a grid of cloned Objects.*

```csharp
using UnityEditor;
using UnityEngine;

// Simple editor script that lets you clone your object in a grid

public class IntSliderExample : EditorWindow
{
    int cloneTimesX  = 1;
    int cloneTimesY  = 1;
    int cloneTimesZ  = 1;
    int spacing   = 2;

    [MenuItem("Examples/Editor GUILayout IntSlider usage")]
    static void Init()
    {
        EditorWindow window = GetWindow(typeof(IntSliderExample));
        window.Show();
    }

    void OnGUI()
    {
        cloneTimesX = EditorGUILayout.IntSlider(cloneTimesX, 1, 10);
        cloneTimesY = EditorGUILayout.IntSlider(cloneTimesY, 1, 10);
        cloneTimesZ = EditorGUILayout.IntSlider(cloneTimesZ, 1, 10);

        if (GUILayout.Button("Duplicate object"))
            CloneSelected();
    }

    void CloneSelected()
    {
        if (!Selection.activeGameObject)
        {
            Debug.LogError("Select a GameObject first");
            return;
        }

        for (int i = 0; i < cloneTimesX; i++)
            for (int j = 0; j < cloneTimesY; j++)
                for (int k = 0; k < cloneTimesZ; k++)
                    Instantiate(Selection.activeGameObject, new Vector3(i, j, k) * spacing, Selection.activeGameObject.transform.rotation);
    }
}
```

---

## Declaration

```csharp
public static void IntSlider(SerializedProperty property,
int leftValue,
int rightValue,
params GUILayoutOption[] options);
```

## Declaration

```csharp
public static void IntSlider(SerializedProperty property,
int leftValue,
int rightValue,
string label,
params GUILayoutOption[] options);
```

## Declaration

```csharp
public static void IntSlider(SerializedProperty property,
int leftValue,
int rightValue,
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

Make a slider the user can drag to change an integer value between a min and a max.
