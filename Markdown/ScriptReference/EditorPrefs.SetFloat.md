---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/EditorPrefs.SetFloat.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/EditorPrefs.SetFloat.html"
source_sha256: a98a4db58ab26126995a28ad4da6b4c511a61258b8abbb15a05ae7cfa169ceb4
---

# [EditorPrefs](EditorPrefs.md).SetFloat

## Declaration

```csharp
public static void SetFloat(string key,
float value);
```

### Parameters

| Parameter | Description |
| --- | --- |
| key | Name of key to write float into. |
| value | Float value to write into the storage. |

### Description

Sets the float value of the preference identified by `key`.

```csharp
// Simple script that allows a float value to be editted
// in a slider. The final value is written into the Editor Preferences.

using UnityEngine;
using UnityEditor;
using System;

public class SetFloatExample : EditorWindow
{
    static float floatValue = 0.0f;

    [MenuItem("Examples/Preferences SetFloat Example")]
    static void Init()
    {
        Rect r = new Rect(10, 10, 200, 100);
        SetFloatExample window = (SetFloatExample)EditorWindow.GetWindowWithRect(typeof(SetFloatExample), r);
        window.Show();
    }

    void Awake()
    {
        floatValue = EditorPrefs.GetFloat("FloatExample", floatValue);
    }

    void OnGUI()
    {
        floatValue = EditorGUILayout.Slider(floatValue, -1.0f, 1.0f);
        if (GUILayout.Button("Save float " + Convert.ToString(floatValue) + "?"))
        {
            EditorPrefs.SetFloat("FloatExample", floatValue);
        }
        if (GUILayout.Button("Close"))
            this.Close();
    }
}
```
