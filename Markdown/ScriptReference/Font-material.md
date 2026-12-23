---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Font-material.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Font-material.html"
source_sha256: 660b59106b806185f562608f2bd1ca2ee5625ffeb2e955ee2a11fb76897824c7
---

# [Font](Font.md).material

## Declaration

```csharp
public Material material;
```

### Description

The material used for the font display.

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    // Swap 3D Text font color each second
    // Add this script to a text mesh object
    bool flag = false;
    float rate = 1f;
    TextMesh t;

    void Update()
    {
        t = transform.GetComponent<TextMesh>();
        if (Time.time > rate)
        {
            if (flag)
            {
                t.font.material.color = Color.yellow;
                flag = false;
            }
            else
            {
                t.font.material.color = Color.red;
                flag = true;
            }
            rate += 1;
        }
        t.text = "This is a 3D text changing colors!";
    }
}
```
