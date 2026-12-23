---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/GUISkin-font.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/GUISkin-font.html"
source_sha256: dbc6c7b96ba7f6130d0d55828447626df5554ea792bb639a38afa90cb33f6f4c
---

# [GUISkin](GUISkin.md).font

[Switch to Manual](../Manual/class-GUISkin.md "Go to GUISkin Component in the Manual")

## Declaration

```csharp
public Font font;
```

### Description

The default font to use for all styles.

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    // Modifies the font only of the current GUISkin.

    public Font font;

    void OnGUI()
    {
        if (!font)
        {
            Debug.LogError("No font found, assign one in the inspector.");
            return;
        }
        GUI.skin.font = font;

        GUILayout.Label("This is a label with the font");
        GUILayout.Button("And this is a button");
    }
}
```
