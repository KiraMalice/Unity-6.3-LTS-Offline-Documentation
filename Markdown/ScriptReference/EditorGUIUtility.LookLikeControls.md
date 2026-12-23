---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/EditorGUIUtility.LookLikeControls.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/EditorGUIUtility.LookLikeControls.html"
source_sha256: 601f1f2193d7bf67b9bfadb03956a41eb4c3c2e28d2313d58d36382e9996fecd
---

# [EditorGUIUtility](EditorGUIUtility.md).LookLikeControls

## Declaration

```csharp
Obsolete 


public static void LookLikeControls(float _labelWidth,
float _fieldWidth);
```

## Declaration

```csharp

```

## Declaration

```csharp

```

### Parameters

| Parameter | Description |
| --- | --- |
| labelWidth | Width to use for prefixed labels. |
| fieldWidth | Width of text entries. |

### Description

Make all [EditorGUI](EditorGUI.md) look like regular controls.

This will make the default styles used by [EditorGUI](EditorGUI.md) look like controls (e.g. [EditorGUI.Popup](EditorGUI.Popup.md) becomes a full popup menu).  
  
![](../../StaticFiles/ScriptRefImages/EditorGUIUtilityLookLikeControls.png)  
*Editor window with "LookLikeControls" look.*

```csharp
using UnityEngine;
using UnityEditor;


// Simple editor window that shows the difference between
// Look like controls and look like inspector

class LookLikeControlsInspector : EditorWindow
{
    int integer1 = 0;
    float float1 = 5.5f;

    [MenuItem("Examples/Look Like Controls - Inspector")]
    static void Init()
    {
        var window = GetWindow<LookLikeControlsInspector>();
        window.Show();
    }

    void OnGUI()
    {
        EditorGUIUtility.LookLikeInspector();
        EditorGUILayout.TextField("Text Field:", "Hello There");
        EditorGUILayout.IntField("Int Field:", integer1);
        EditorGUILayout.FloatField("Float Field:", float1);
        EditorGUILayout.Space();
        EditorGUIUtility.LookLikeControls();
        EditorGUILayout.TextField("Text Field", "Hello There");
        EditorGUILayout.IntField("Int Field:", integer1);
        EditorGUILayout.FloatField("Float Field:", float1);
    }
}
```
