---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/GUIStyle-active.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/GUIStyle-active.html"
source_sha256: 32f7af746c41587a252e0fd6e0c4736c62aecf357a3eb73a56367f840d4ed894
---

# [GUIStyle](GUIStyle.md).active

[Switch to Manual](../Manual/class-GUIStyle.md "Go to GUIStyle Component in the Manual")

## Declaration

```csharp
public GUIStyleState active;
```

### Description

Rendering settings for when the control is pressed down.

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    // Assigns a texture to button for when the control
    // is pressed down

    Texture2D aTexture;

    void OnGUI()
    {
        if (!aTexture)
        {
            Debug.LogError("Assign a texture on the editor first");
            return;
        }

        GUI.skin.button.active.background = aTexture;
    }
}
```
