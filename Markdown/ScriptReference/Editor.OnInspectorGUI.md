---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Editor.OnInspectorGUI.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Editor.OnInspectorGUI.html"
source_sha256: cc2e9bb5101e9f813b692138c266c808a9de99425d393d1a1d57c3af84bfe22f
---

# [Editor](Editor.md).OnInspectorGUI

## Declaration

```csharp
public void OnInspectorGUI();
```

### Description

Implement this function to make a custom inspector.

Inside this function you can add your own custom IMGUI based GUI for the inspector
of a specific object class.  
  
**Note:** This function has to be overridden in order to work.  
  
Additional resources: [Editor.DrawDefaultInspector](Editor.DrawDefaultInspector.md).  
  
The example below shows how a custom label can be created by using `override`:

```csharp
using UnityEngine;
using System.Collections;
using UnityEditor;

// Creates a custom Label on the inspector for all the scripts named ScriptName
// Make sure you have a ScriptName script in your
// project, else this will not work.
[CustomEditor(typeof(ScriptName))]
public class TestOnInspector : Editor
{
    public override void OnInspectorGUI()
    {
        GUILayout.Label ("This is a Label in a Custom Editor");
    }
}
```
