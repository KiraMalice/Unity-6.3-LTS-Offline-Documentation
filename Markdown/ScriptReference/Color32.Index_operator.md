---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Color32.Index_operator.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Color32.Index_operator.html"
source_sha256: 822a089a8f08d3dee50b750d610f6a6d368cebe14f497c29f7dcd62f1c71bbd8
---

# [Color32](Color32.md).this[int]

## Declaration

```csharp
public byte this[int];
```

### Description

Access the red (r), green (g), blue (b), and alpha (a) color components using [0], [1], [2], [3] respectively.

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    Color32 color = new Color32(0, 0, 0, 0);
    void Start()
    {
        //The same as color.g = 255
        color[1] = 255;
    }
}
```
