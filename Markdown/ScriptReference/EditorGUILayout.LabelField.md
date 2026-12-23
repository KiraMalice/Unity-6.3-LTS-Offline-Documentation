---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/EditorGUILayout.LabelField.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/EditorGUILayout.LabelField.html"
source_sha256: ee00e3f7f4604b6242c5bec30c5c6129cfa96a338cbfbf636a69a93df26cf357
---

# [EditorGUILayout](EditorGUILayout.md).LabelField

## Declaration

```csharp
public static void LabelField(string label,
params GUILayoutOption[] options);
```

## Declaration

```csharp
public static void LabelField(string label,
GUIStyle style,
params GUILayoutOption[] options);
```

## Declaration

```csharp
public static void LabelField(GUIContent label,
params GUILayoutOption[] options);
```

## Declaration

```csharp
public static void LabelField(GUIContent label,
GUIStyle style,
params GUILayoutOption[] options);
```

## Declaration

```csharp
public static void LabelField(string label,
string label2,
params GUILayoutOption[] options);
```

## Declaration

```csharp
public static void LabelField(string label,
string label2,
GUIStyle style,
params GUILayoutOption[] options);
```

## Declaration

```csharp
public static void LabelField(GUIContent label,
GUIContent label2,
params GUILayoutOption[] options);
```

## Declaration

```csharp
public static void LabelField(GUIContent label,
GUIContent label2,
GUIStyle style,
params GUILayoutOption[] options);
```

### Parameters

| Parameter | Description |
| --- | --- |
| label | Label in front of the label field. |
| label2 | The label to show to the right. |
| options | An optional list of layout options that specify extra layout properties. Any values passed in here will override settings defined by the `style`.  Additional resources: [GUILayout.Width](GUILayout.Width.md), [GUILayout.Height](GUILayout.Height.md), [GUILayout.MinWidth](GUILayout.MinWidth.md), [GUILayout.MaxWidth](GUILayout.MaxWidth.md), [GUILayout.MinHeight](GUILayout.MinHeight.md), [GUILayout.MaxHeight](GUILayout.MaxHeight.md), [GUILayout.ExpandWidth](GUILayout.ExpandWidth.md), [GUILayout.ExpandHeight](GUILayout.ExpandHeight.md). |

### Description

Make a label field. (Useful for showing read-only info.)

![](../../StaticFiles/ScriptRefImages/EditorGUILayoutLabel.png)
  
*Shows a label in the editor (Label) with the seconds since the editor started (Label2).*

```csharp
// Shows a label in the editor with the seconds since the editor started
using UnityEditor;
using UnityEngine;

public class LabelFieldExample : EditorWindow
{
    [MenuItem("Examples/Editor GUILayout Label Usage")]
    static void Init()
    {
        LabelFieldExample window = (LabelFieldExample)EditorWindow.GetWindow(typeof(LabelFieldExample), true, "My Empty Window");
        window.Show();
    }

    void OnGUI()
    {
        EditorGUILayout.LabelField("Time since start: ",
            EditorApplication.timeSinceStartup.ToString());
        this.Repaint();
    }
}
```
