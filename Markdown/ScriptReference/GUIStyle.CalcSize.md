---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/GUIStyle.CalcSize.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/GUIStyle.CalcSize.html"
source_sha256: 96572f65dce4655546e9fd0ce6c09dad130dae2c0e43619b81c524ad714f1d91
---

# [GUIStyle](GUIStyle.md).CalcSize

[Switch to Manual](../Manual/class-GUIStyle.md "Go to GUIStyle Component in the Manual")

## Declaration

```csharp
public Vector2 CalcSize(GUIContent content);
```

### Description

Calculate the size of some content if it is rendered with this style.

This function does not take word wrapping into account. To do that, you
need to determine the allocated width and then call [CalcHeight](GUIStyle.CalcHeight.md) to figure out
the word wrapped height.

```csharp
// Example for the GUIStyle.CalcSize

using UnityEngine;

public class CalcSizeExample : MonoBehaviour
{
    string s;

    void Start()
    {
        s = "A string for GUIContent()";
    }

    void OnGUI()
    {
        GUIContent content = new GUIContent(s);

        GUIStyle style = GUI.skin.box;
        style.alignment = TextAnchor.MiddleCenter;

        // Compute how large the button needs to be.
        Vector2 size = style.CalcSize(content);

        // make the Box double sized
        GUI.Box(new Rect(10.0f, 10.0f, 2.0f * size.x, 2.0f * size.y), s);
    }
}
```
