---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/EditorGUI.Toggle.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/EditorGUI.Toggle.html"
source_sha256: 2d1ac75784a3de6f164ba410c795aa0926088d565fa32c37838baca164d354f2
---

# [EditorGUI](EditorGUI.md).Toggle

## Declaration

```csharp
public static bool Toggle(Rect position,
bool value);
```

## Declaration

```csharp
public static bool Toggle(Rect position,
string label,
bool value);
```

## Declaration

```csharp
public static bool Toggle(Rect position,
bool value,
GUIStyle style);
```

## Declaration

```csharp
public static bool Toggle(Rect position,
string label,
bool value,
GUIStyle style);
```

## Declaration

```csharp
public static bool Toggle(Rect position,
GUIContent label,
bool value);
```

## Declaration

```csharp
public static bool Toggle(Rect position,
GUIContent label,
bool value,
GUIStyle style);
```

### Parameters

| Parameter | Description |
| --- | --- |
| position | Rectangle on the screen to use for the toggle. |
| label | Optional label in front of the toggle. |
| value | The shown state of the toggle. |
| style | Optional [GUIStyle](GUIStyle.md). |

### Returns

**bool**
The selected state of the toggle.

### Description

Makes a toggle.

![](../../StaticFiles/ScriptRefImages/EditorGUIToggle.png)
  
*Toggle control in an Editor Window.*

```csharp
// Use a toggle button to show/hide a button that can close the window.
using UnityEngine;
using UnityEditor;

class EditorGUIToggle : EditorWindow
{
    bool showClose =  true;

    [MenuItem("Examples/EditorGUI Toggle usage")]
    static void Init()
    {
        EditorGUIToggle window = (EditorGUIToggle)GetWindow(typeof(EditorGUIToggle), true, "My Empty Window");
        window.Show();
    }

    void OnGUI()
    {
        showClose = EditorGUI.Toggle(new Rect(0, 5, position.width, 20),
            "Show Close Button",
            showClose);
        if (showClose)
            if (GUI.Button(new Rect(0, 25, position.width, 100), "Close Window!"))
                this.Close();
    }
}
```
