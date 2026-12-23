---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/EditorGUILayout.BeginHorizontal.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/EditorGUILayout.BeginHorizontal.html"
source_sha256: b4195331fe7569c49113ec508396e666844e5ccbcaae3d12620de3f889b20aef
---

# [EditorGUILayout](EditorGUILayout.md).BeginHorizontal

## Declaration

```csharp
public static Rect BeginHorizontal(params GUILayoutOption[] options);
```

## Declaration

```csharp
public static Rect BeginHorizontal(GUIStyle style,
params GUILayoutOption[] options);
```

### Parameters

| Parameter | Description |
| --- | --- |
| style | Optional [GUIStyle](GUIStyle.md). |
| options | An optional list of layout options that specify extra layout properties. Any values passed in here will override settings defined by the `style`.  Additional resources: [GUILayout.Width](GUILayout.Width.md), [GUILayout.Height](GUILayout.Height.md), [GUILayout.MinWidth](GUILayout.MinWidth.md), [GUILayout.MaxWidth](GUILayout.MaxWidth.md), [GUILayout.MinHeight](GUILayout.MinHeight.md), [GUILayout.MaxHeight](GUILayout.MaxHeight.md), [GUILayout.ExpandWidth](GUILayout.ExpandWidth.md), [GUILayout.ExpandHeight](GUILayout.ExpandHeight.md). |

### Description

Begin a horizontal group and get its rect back.

This is an extension to [GUILayout.BeginHorizontal](GUILayout.BeginHorizontal.md). It can be used for making compound controls.  
  
![](../../StaticFiles/ScriptRefImages/BeginEndHorizontalExample.png)  
*Horizontal Compound group.*

```csharp
// Create a Horizontal Compound Button

using UnityEngine;
using UnityEditor;

public class BeginEndHorizontalExample : EditorWindow
{
    [MenuItem("Examples/Begin-End Horizontal usage")]
    static void Init()
    {
        BeginEndHorizontalExample window = (BeginEndHorizontalExample)GetWindow(typeof(BeginEndHorizontalExample));
        window.Show();
    }

    void OnGUI()
    {
        Rect r = EditorGUILayout.BeginHorizontal("Button");
        if (GUI.Button(r, GUIContent.none))
            Debug.Log("Go here");
        GUILayout.Label("I'm inside the button");
        GUILayout.Label("So am I");
        EditorGUILayout.EndHorizontal();
    }
}
```
