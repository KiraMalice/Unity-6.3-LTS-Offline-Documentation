---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/GUIStyle-name.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/GUIStyle-name.html"
source_sha256: 6c9092b2957e3f9d8948a2f55dbaed64e3c41e1a5397dd22b421d8e270a742f7
---

# [GUIStyle](GUIStyle.md).name

[Switch to Manual](../Manual/class-GUIStyle.md "Go to GUIStyle Component in the Manual")

## Declaration

```csharp
public string name;
```

### Description

The name of this GUIStyle. Used for getting them based on name.

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    // Prints the name of the style.

    void OnGUI()
    {
        Debug.Log(GUI.skin.button.name);
    }
}
```
