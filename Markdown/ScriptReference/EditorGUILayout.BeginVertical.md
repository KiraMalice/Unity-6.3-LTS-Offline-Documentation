---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/EditorGUILayout.BeginVertical.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/EditorGUILayout.BeginVertical.html"
source_sha256: 15f9fb78e4a4824dc494c7ac36d32efc5655fb67990c007d8b0b805f5556abc9
---

# [EditorGUILayout](EditorGUILayout.md).BeginVertical

## Declaration

```csharp
public static Rect BeginVertical(params GUILayoutOption[] options);
```

## Declaration

```csharp
public static Rect BeginVertical(GUIStyle style,
params GUILayoutOption[] options);
```

## Declaration

```csharp

```

### Parameters

| Parameter | Description |
| --- | --- |
| style | Optional [GUIStyle](GUIStyle.md). |
| options | An optional list of layout options that specify extra layout properties. Any values passed in here will override settings defined by the `style`.  Additional resources: [GUILayout.Width](GUILayout.Width.md), [GUILayout.Height](GUILayout.Height.md), [GUILayout.MinWidth](GUILayout.MinWidth.md), [GUILayout.MaxWidth](GUILayout.MaxWidth.md), [GUILayout.MinHeight](GUILayout.MinHeight.md), [GUILayout.MaxHeight](GUILayout.MaxHeight.md), [GUILayout.ExpandWidth](GUILayout.ExpandWidth.md), [GUILayout.ExpandHeight](GUILayout.ExpandHeight.md). |

### Description

Begin a vertical group and get its rect back.

This is an extension to [GUILayout.BeginVertical](GUILayout.BeginVertical.md). It can be used for
making compound controls.  
  
![](../../StaticFiles/ScriptRefImages/BeginEndVerticalExample.png)  
*Vertical Compound group.*

```csharp
// Create a Vertical Compound Button

using UnityEngine;
using UnityEditor;

public class BeginVerticalExample : EditorWindow
{
    [MenuItem("Examples/Begin-End Vertical usage")]
    static void Init()
    {
        BeginVerticalExample window = (BeginVerticalExample)
            EditorWindow.GetWindow(typeof(BeginVerticalExample), true, "My Empty Window");
        window.Show();
    }

    void OnGUI()
    {
        Rect r = (Rect)EditorGUILayout.BeginVertical("Button");
        if (GUI.Button(r, GUIContent.none))
            Debug.Log("Go here");
        GUILayout.Label("I'm inside the button");
        GUILayout.Label("So am I");
        EditorGUILayout.EndVertical();
    }
}
```
