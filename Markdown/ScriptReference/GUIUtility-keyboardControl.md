---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/GUIUtility-keyboardControl.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/GUIUtility-keyboardControl.html"
source_sha256: be28f0512011d7827614ce9cdcff1e6d41e5df4d86b34ed249e854cc493a21cc
---

# [GUIUtility](GUIUtility.md).keyboardControl

## Declaration

```csharp
public static int keyboardControl;
```

### Description

The controlID of the control that has keyboard focus.

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    // Click on the text field to see the id of the control.

    string str = "A String!";
    void OnGUI()
    {
        str = GUILayout.TextField(str, 10);
        Debug.Log("id: " + GUIUtility.keyboardControl);
    }
}
```
