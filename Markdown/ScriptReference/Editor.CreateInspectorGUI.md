---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Editor.CreateInspectorGUI.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Editor.CreateInspectorGUI.html"
source_sha256: 6caa7dabb8d3694350a9dd5075f57901e96d498d62ff78a1354fff000ab2ce8e
---

# [Editor](Editor.md).CreateInspectorGUI

## Declaration

```csharp
public UIElements.VisualElement CreateInspectorGUI();
```

### Description

Implement this method to make a custom UIElements inspector.

Inside this method, you can create your own custom UIElements inspector for a specific object class.  
  
**Note:** This function has to be overridden in order to work.  
  
The example below shows how to use `override` to create a custom label.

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
    public override VisualElement CreateInspectorGUI()
    {
        return new Label("This is a Label in a Custom Editor");
    }
}
```
