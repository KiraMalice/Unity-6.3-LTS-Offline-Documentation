---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/MonoBehaviour.OnGUI.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/MonoBehaviour.OnGUI.html"
source_sha256: dc42fb570eaac6437d372a1bb9f7e28a5c9023bd04c0a1eaacc7fb2263d2f085
---

# [MonoBehaviour](MonoBehaviour.md).OnGUI()

[Switch to Manual](../Manual/class-MonoBehaviour.md "Go to MonoBehaviour Component in the Manual")

## Declaration

```csharp

```

### Description

OnGUI is called for rendering and handling GUI events.

OnGUI is the only function that can implement the ["Immediate Mode" GUI (IMGUI)](../Manual/GUIScriptingGuide.md) system for rendering and handling GUI events. Your OnGUI implementation might be called several times per frame (one call per event). For more information on GUI events see the [Event](Event.md) reference.
If the MonoBehaviour's enabled property is set to false, OnGUI() will not be called.

```csharp
using UnityEngine;
using System.Collections;

public class ExampleClass : MonoBehaviour
{
    void OnGUI()
    {
        if (GUI.Button(new Rect(10, 10, 150, 100), "I am a button"))
        {
            print("You clicked the button!");
        }
    }
}
```

For more information, see the [GUI Scripting Guide](../Manual/GUIScriptingGuide.md).
