---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/GUIUtility-hotControl.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/GUIUtility-hotControl.html"
source_sha256: 97d05064f24ff6efa952d68af211f70fedea5a54dd357a4f1a1ff3ef4237a942
---

# [GUIUtility](GUIUtility.md).hotControl

## Declaration

```csharp
public static int hotControl;
```

### Description

The controlID of the current hot control.

The hot control is one that is temporarily active. When the user mousedown's on a button, it becomes hot.   
No other controls are allowed to respond to mouse events while some other control is hot.  
once the user mouseup's, the control sets `hotControl` to 0 in order to indicate that other controls can now respond to user input.

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    // Click on the button to see the id

    void OnGUI()
    {
        GUILayout.Button("Press Me!");
        Debug.Log("id: " + GUIUtility.hotControl);
    }
}
```
