---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/GUIStyleState-background.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/GUIStyleState-background.html"
source_sha256: a86a608f9bb5c87ea436ba7e0cf1f5c57f6958d9d5847e21fc8c713f8a8f268e
---

# [GUIStyleState](GUIStyleState.md).background

## Declaration

```csharp
public Texture2D background;
```

### Description

The background image used by GUI elements in this given state.

See also: [scaledBackgrounds](GUIStyleState-scaledBackgrounds.md).

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    // Assigns a texture to customStyles[0] for when the control
    // is pressed down

    Texture2D aTexture;

    void OnGUI()
    {
        if (!aTexture)
        {
            Debug.LogError("Assign a texture on the editor first");
            return;
        }
        if (GUI.skin.customStyles.Length > 0)
        {
            GUI.skin.customStyles[0].active.background = aTexture;
        }
    }
}
```
