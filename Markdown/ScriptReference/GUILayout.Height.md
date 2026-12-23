---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/GUILayout.Height.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/GUILayout.Height.html"
source_sha256: 0d640961b9985a9bcc7cb1055f422586f6a6ea27dc8981b070abce3cd5dc5550
---

# [GUILayout](GUILayout.md).Height

## Declaration

```csharp
public static GUILayoutOption Height(float height);
```

### Description

Option passed to a control to give it an absolute height.

**Note:** This option will override the Automatic height Layout parameter  
  
![](../../StaticFiles/ScriptRefImages/GUILayoutHeight.png)  
*Fixed Height for a GUI Control.*

```csharp
using UnityEngine;

public class ExampleScript : MonoBehaviour
{
    // Draws a  button with a  fixed height
    void OnGUI()
    {
        GUILayout.Button("A Button with fixed height", GUILayout.Height(300));
    }
}
```
