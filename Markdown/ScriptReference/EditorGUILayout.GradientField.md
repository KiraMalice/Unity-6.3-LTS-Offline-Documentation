---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/EditorGUILayout.GradientField.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/EditorGUILayout.GradientField.html"
source_sha256: e53234e2e8cb7f0a48e1eed12d4270446bb628bea2d487e99dce116e193e6ec9
---

# [EditorGUILayout](EditorGUILayout.md).GradientField

## Declaration

```csharp
public static Gradient GradientField(Gradient value,
params GUILayoutOption[] options);
```

## Declaration

```csharp
public static Gradient GradientField(string label,
Gradient value,
params GUILayoutOption[] options);
```

## Declaration

```csharp
public static Gradient GradientField(GUIContent label,
Gradient value,
params GUILayoutOption[] options);
```

## Declaration

```csharp
public static Gradient GradientField(GUIContent label,
Gradient value,
bool hdr,
params GUILayoutOption[] options);
```

### Parameters

| Parameter | Description |
| --- | --- |
| label | Optional label to display in front of the field. |
| value | The gradient to edit. |
| options | An optional list of layout options that specify extra layout properties. Any values passed in here will override settings defined by the `style`.  Additional resources: [GUILayout.Width](GUILayout.Width.md), [GUILayout.Height](GUILayout.Height.md), [GUILayout.MinWidth](GUILayout.MinWidth.md), [GUILayout.MaxWidth](GUILayout.MaxWidth.md), [GUILayout.MinHeight](GUILayout.MinHeight.md), [GUILayout.MaxHeight](GUILayout.MaxHeight.md), [GUILayout.ExpandWidth](GUILayout.ExpandWidth.md), [GUILayout.ExpandHeight](GUILayout.ExpandHeight.md). |

### Returns

**Gradient**
The gradient edited by the user.

### Description

Make a field for editing a [Gradient](Gradient.md).

```csharp
using System.Collections;
using System.Collections.Generic;
using UnityEngine;
using UnityEditor;

public class EditorGUIGradientField : EditorWindow
{
    Gradient gradient = new Gradient();

    [MenuItem("Examples/Gradient Field demo")]
    static void Init()
    {
        EditorWindow window = GetWindow(typeof(EditorGUIGradientField));
        window.position = new Rect(0, 0, 400, 199);
        window.Show();
    }

    void OnGUI()
    {
        gradient = EditorGUILayout.GradientField(
            "Gradient", gradient);
    }
}
```
