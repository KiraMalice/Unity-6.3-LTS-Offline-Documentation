---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/GUI.EndGroup.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/GUI.EndGroup.html"
source_sha256: b64b09e58ee82bdb156e9bdbd735a2732c77259e4e8f3fe1a0aa2d4d24b568d2
---

# [GUI](GUI.md).EndGroup

## Declaration

```csharp
public static void EndGroup();
```

### Description

End a group.

Should be attached with [GUI.BeginGroup](GUI.BeginGroup.md).  
  
Additional resources: [BeginGroup](GUI.BeginGroup.md).

```csharp
using UnityEngine;
using System.Collections;

public class ExampleClass : MonoBehaviour
{
    void OnGUI()
    {
        // Constrain all drawing to be within a 800x600 pixel area centered on the screen.
        GUI.BeginGroup(new Rect(Screen.width / 2 - 400, Screen.height / 2 - 300, 800, 600));

        // Draw a box in the new coordinate space defined by the BeginGroup.
        // Notice how (0,0) has now been moved on-screen
        GUI.Box(new Rect(0, 0, 800, 600), "This box is now centered! - here you would put your main menu");

        // We need to match all BeginGroup calls with an EndGroup
        GUI.EndGroup();
    }
}
```
