---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/EditorGUILayout.BeginScrollView.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/EditorGUILayout.BeginScrollView.html"
source_sha256: 39596c7668a7ced2370fcd00ff6eda66792e7e3cf01a72422f2bd79704a6f84d
---

# [EditorGUILayout](EditorGUILayout.md).BeginScrollView

## Declaration

```csharp
public static Vector2 BeginScrollView(Vector2 scrollPosition,
params GUILayoutOption[] options);
```

## Declaration

```csharp
public static Vector2 BeginScrollView(Vector2 scrollPosition,
bool alwaysShowHorizontal,
bool alwaysShowVertical,
params GUILayoutOption[] options);
```

## Declaration

```csharp
public static Vector2 BeginScrollView(Vector2 scrollPosition,
GUIStyle horizontalScrollbar,
GUIStyle verticalScrollbar,
params GUILayoutOption[] options);
```

## Declaration

```csharp
public static Vector2 BeginScrollView(Vector2 scrollPosition,
GUIStyle style,
params GUILayoutOption[] options);
```

## Declaration

```csharp
public static Vector2 BeginScrollView(Vector2 scrollPosition,
bool alwaysShowHorizontal,
bool alwaysShowVertical,
GUIStyle horizontalScrollbar,
GUIStyle verticalScrollbar,
GUIStyle background,
params GUILayoutOption[] options);
```

## Declaration

```csharp

```

### Parameters

| Parameter | Description |
| --- | --- |
| scrollPosition | The position to use display. |
| style | Optional [GUIStyle](GUIStyle.md) to use for the background. |
| background | Optional [GUIStyle](GUIStyle.md) to use for the background. |
| alwaysShowHorizontal | Optional parameter to always show the horizontal scrollbar. If false or left out, it is only shown when the content inside the ScrollView is wider than the scrollview itself. |
| alwaysShowVertical | Optional parameter to always show the vertical scrollbar. If false or left out, it is only shown when content inside the ScrollView is taller than the scrollview itself. |
| horizontalScrollbar | Optional [GUIStyle](GUIStyle.md) to use for the horizontal scrollbar. If left out, the `horizontalScrollbar` style from the current [GUISkin](GUISkin.md) is used. |
| verticalScrollbar | Optional [GUIStyle](GUIStyle.md) to use for the vertical scrollbar. If left out, the `verticalScrollbar` style from the current [GUISkin](GUISkin.md) is used. |

### Returns

**Vector2**
The modified scrollPosition. Feed this back into the variable you pass in, as shown in the example.

### Description

Begin an automatically laid out scrollview.

These work just like [GUILayout.BeginScrollView](GUILayout.BeginScrollView.md) but feel more application-like and should be used in the editor  
  
![](../../StaticFiles/ScriptRefImages/BeginEndScrollView.png)  
*Label inside a scroll view.*

```csharp
using System.Collections;
using System.Collections.Generic;
using UnityEngine;
using UnityEditor;

public class BeginScrollViewExample : EditorWindow
{
    Vector2 scrollPos;
    string t = "This is a string inside a Scroll view!";

    [MenuItem("Examples/Begin Scroll View Example")]
    static void Init()
    {
        BeginScrollViewExample window = (BeginScrollViewExample)EditorWindow.GetWindow(typeof(BeginScrollViewExample), true, "BeginEndScrollViewExample");
        window.Show();
    }

    void OnGUI()
    {
        EditorGUILayout.BeginHorizontal();
        scrollPos =
            EditorGUILayout.BeginScrollView(scrollPos, GUILayout.Width(100), GUILayout.Height(100));
        GUILayout.Label(t);
        EditorGUILayout.EndScrollView();
        if (GUILayout.Button("Add More Text", GUILayout.Width(100), GUILayout.Height(100)))
            t += " \nAnd this is more text!";
        EditorGUILayout.EndHorizontal();
        if (GUILayout.Button("Clear"))
            t = "";
    }
}
```
