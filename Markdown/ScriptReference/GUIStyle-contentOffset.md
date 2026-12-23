---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/GUIStyle-contentOffset.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/GUIStyle-contentOffset.html"
source_sha256: 2fad7f26ef720d8566ba7b410e9b21a8c4b3e72f61e77e540943b93ffde99abe
---

# [GUIStyle](GUIStyle.md).contentOffset

[Switch to Manual](../Manual/class-GUIStyle.md "Go to GUIStyle Component in the Manual")

## Declaration

```csharp
public Vector2 contentOffset;
```

### Description

Pixel offset to apply to the content of this GUIstyle.

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    // Prints the value of contentOffset.

    void OnGUI()
    {
        Debug.Log(GUI.skin.button.contentOffset);
    }
}
```
