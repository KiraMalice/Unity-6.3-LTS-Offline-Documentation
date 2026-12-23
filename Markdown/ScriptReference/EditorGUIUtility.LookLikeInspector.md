---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/EditorGUIUtility.LookLikeInspector.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/EditorGUIUtility.LookLikeInspector.html"
source_sha256: f8b08f70375deaac504c1829bb1190038c14981a4a9ea8d5019e505b3cc97b1f
---

**Method group is Obsolete**

# [EditorGUIUtility](EditorGUIUtility.md).LookLikeInspector

## Declaration

```csharp
Obsolete 


public static void LookLikeInspector();
```

### Description

Make all [EditorGUI](EditorGUI.md) look like simplified outline view controls.

This will make the default styles used by EditorGUI look like it does in the inspector.  
  
![](../../StaticFiles/ScriptRefImages/EditorGUIUtilityLookLikeInspector.png)  
*Editor window with "LookLikeInspector" look.*  
  
Additional resources: [LookLikeControls](EditorGUIUtility.LookLikeControls.md).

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

Note that calling LookLikeInspector will set the indent level to 1 if it was 0 to start with.
