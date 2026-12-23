---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/EditorGUI.IntSlider.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/EditorGUI.IntSlider.html"
source_sha256: 7838a540f6a71ad09bd1730ff9a43db31128e64f12ca4509d63789bd2903fe4b
---

# [EditorGUI](EditorGUI.md).IntSlider

## Declaration

```csharp
public static int IntSlider(Rect position,
int value,
int leftValue,
int rightValue);
```

## Declaration

```csharp
public static int IntSlider(Rect position,
string label,
int value,
int leftValue,
int rightValue);
```

## Declaration

```csharp
public static int IntSlider(Rect position,
GUIContent label,
int value,
int leftValue,
int rightValue);
```

### Parameters

| Parameter | Description |
| --- | --- |
| position | Rectangle on the screen to use for the slider. |
| label | Optional label in front of the slider. |
| value | The value the slider shows. This determines the position of the draggable thumb. |
| leftValue | The value at the left end of the slider. |
| rightValue | The value at the right end of the slider. |

### Returns

**int**
The value that has been set by the user.

### Description

Makes a slider the user can drag to change an integer value between a min and a max.

![](../../StaticFiles/ScriptRefImages/EditorGUIIntSlider.png)
  
*Int Slider in an Editor Window.*

```csharp
using UnityEditor;
using UnityEngine;
using System.Collections;

// Simple editor script that lets you clone your object in a grid

public class EditorGUIIntSlider : EditorWindow
{
    int cloneTimesX = 1;
    int cloneTimesY = 1;
    int cloneTimesZ = 1;
    int spacing = 2;

    [MenuItem("Examples/Editor GUI int slider usage")]
    static void Init()
    {
        UnityEditor.EditorWindow window = GetWindow(typeof(EditorGUIIntSlider));
        window.position = new Rect(100, 100, 250, 100);
        window.Show();
    }

    void OnGUI()
    {
        cloneTimesX = EditorGUI.IntSlider(new Rect(0, 0, position.width, 20), cloneTimesX.ToString(), cloneTimesX, 1, 10);
        cloneTimesY = EditorGUI.IntSlider(new Rect(0, 25, position.width, 20), cloneTimesY.ToString(), cloneTimesY, 1, 10);
        cloneTimesZ = EditorGUI.IntSlider(new Rect(0, 50, position.width, 20), cloneTimesZ.ToString(), cloneTimesZ, 1, 10);

        if (GUI.Button(new Rect(0, 75, position.width, 15), "Make Grid!"))
        {
            CloneSelected();
        }
    }

    void CloneSelected()
    {
        if (!Selection.activeGameObject)
        {
            Debug.Log("Select a GameObject first");
            return;
        }

        for (int i = 0; i < cloneTimesX; i++)
        {
            for (int j = 0; j < cloneTimesY; j++)
            {
                for (int k = 0; k < cloneTimesZ; k++)
                {
                    Instantiate(Selection.activeGameObject,
                        new Vector3(i, j, k) * spacing,
                        Selection.activeGameObject.transform.rotation);
                }
            }
        }
    }
}
```

---

## Declaration

```csharp
public static void IntSlider(Rect position,
SerializedProperty property,
int leftValue,
int rightValue);
```

## Declaration

```csharp
public static void IntSlider(Rect position,
SerializedProperty property,
int leftValue,
int rightValue,
string label);
```

## Declaration

```csharp
public static void IntSlider(Rect position,
SerializedProperty property,
int leftValue,
int rightValue,
GUIContent label);
```

### Parameters

| Parameter | Description |
| --- | --- |
| position | Rectangle on the screen to use for the slider. |
| label | Optional label in front of the slider. |
| property | The value the slider shows. This determines the position of the draggable thumb. |
| leftValue | The value at the left end of the slider. |
| rightValue | The value at the right end of the slider. |

### Description

Makes a slider the user can drag to change a value between a min and a max.
