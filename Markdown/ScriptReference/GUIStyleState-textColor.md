---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/GUIStyleState-textColor.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/GUIStyleState-textColor.html"
source_sha256: 173148857ceded4b78287e58d5488a79569c41005b279271d4aa2bbd5abbf230
---

# [GUIStyleState](GUIStyleState.md).textColor

## Declaration

```csharp
public Color textColor;
```

### Description

The text color used by GUI elements in this state.

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    // Sets the text color to yellow of customStyles[0] when an
    // element is turned on and pressed down
    void OnGUI()
    {
        if (GUI.skin.customStyles.Length > 0)
        {
            GUI.skin.customStyles[0].onActive.textColor = Color.yellow;
        }
    }
}
```
