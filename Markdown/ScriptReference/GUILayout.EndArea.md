---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/GUILayout.EndArea.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/GUILayout.EndArea.html"
source_sha256: e38f6c7534dc1559cef0badcb7ba6947c6191eb2d5692ee16393e3d7056c99eb
---

# [GUILayout](GUILayout.md).EndArea

## Declaration

```csharp
public static void EndArea();
```

### Description

Close a GUILayout block started with BeginArea.

![](../../StaticFiles/ScriptRefImages/GUILayoutArea.png)
  
*Explained Area of the example.*

```csharp
using UnityEngine;

public class ExampleScript : MonoBehaviour
{
    void OnGUI()
    {
        GUILayout.BeginArea(new Rect(10, 10, 100, 100));
        GUILayout.Button("Click me");
        GUILayout.Button("Or me");
        // Ends the area started above
        GUILayout.EndArea();
    }
}
```
