---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/GUILayout.Width.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/GUILayout.Width.html"
source_sha256: 168a1c19d73448f2a7c56ecc5c9d66274d3b073e6dbc1822111395bc0f7a2877
---

# [GUILayout](GUILayout.md).Width

## Declaration

```csharp
public static GUILayoutOption Width(float width);
```

### Description

Option passed to a control to give it an absolute width.

![](../../StaticFiles/ScriptRefImages/GUILayoutWidth.png)
  
*Fixed width for a GUI Control.*

```csharp
using UnityEngine;

public class ExampleScript : MonoBehaviour
{
    // Draws a  button with a  fixed width
    void OnGUI()
    {
        GUILayout.Button("A Button with fixed width", GUILayout.Width(300));
    }
}
```
