---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/GUIStyle-none.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/GUIStyle-none.html"
source_sha256: 89cd23cfaedaa03c107c2135772fe76425df4db6517a4640ab0dee8aab145660
---

# [GUIStyle](GUIStyle.md).none

[Switch to Manual](../Manual/class-GUIStyle.md "Go to GUIStyle Component in the Manual")

## Declaration

```csharp
public static GUIStyle none;
```

### Description

Shortcut for an empty GUIStyle.

This style contains no decoration and just renders everything in the default font.

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    void OnGUI()
    {
        // Make a button with no decoration
        GUI.Button(new Rect(0, 0, 250, 100), "Basic Button", GUIStyle.none);
    }
}
```
