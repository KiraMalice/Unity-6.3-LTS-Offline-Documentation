---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/MonoBehaviour-useGUILayout.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/MonoBehaviour-useGUILayout.html"
source_sha256: 363eeec35061a3983ab0dd4bfdf38ecc16993865de55927fda308f5e6ae8cc97
---

# [MonoBehaviour](MonoBehaviour.md).useGUILayout

[Switch to Manual](../Manual/class-MonoBehaviour.md "Go to MonoBehaviour Component in the Manual")

## Declaration

```csharp
public bool useGUILayout;
```

### Description

Disabling this lets you skip the GUI layout phase.

It can only be used if you do not use [GUI.Window](GUI.Window.md) and GUILayout inside of this OnGUI call.

```csharp
using UnityEngine;
using System.Collections;

public class ExampleClass : MonoBehaviour
{
    public void Start()
    {
        //Disabling this lets you skip the GUI layout phase.
        useGUILayout = false;
    }
}
```
