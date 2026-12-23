---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/GUIStyle-onNormal.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/GUIStyle-onNormal.html"
source_sha256: 80dd7f23658ac0e8446da0f14372048d28b05589112c5231dd1cdda6d0f00f77
---

# [GUIStyle](GUIStyle.md).onNormal

[Switch to Manual](../Manual/class-GUIStyle.md "Go to GUIStyle Component in the Manual")

## Declaration

```csharp
public GUIStyleState onNormal;
```

### Description

Rendering settings for when the control is turned on.

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    void OnGUI()
    {
        GUI.skin.button.onNormal.textColor = Color.red;
    }
}
```
