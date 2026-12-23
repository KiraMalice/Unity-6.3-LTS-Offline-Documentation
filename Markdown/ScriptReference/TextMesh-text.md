---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/TextMesh-text.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/TextMesh-text.html"
source_sha256: ce3eff1f416f7a5d1631b1ed774074d3397e6f2ccf80bd4a136d6f705e0fdc6b
---

# [TextMesh](TextMesh.md).text

[Switch to Manual](../Manual/class-TextMesh.md "Go to TextMesh Component in the Manual")

## Declaration

```csharp
public string text;
```

### Description

The specified input text to display.

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    void Start()
    {
        // Set the text of the attached Text mesh
        GetComponent<TextMesh>().text = "Hello World";
    }
}
```
