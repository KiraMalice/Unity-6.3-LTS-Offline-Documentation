---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Cubemap-format.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Cubemap-format.html"
source_sha256: 95c484d082b4e526714a7460ad8230432d57af50ff7017bfc99d6e11ed853dfd
---

# [Cubemap](Cubemap.md).format

## Declaration

```csharp
public TextureFormat format;
```

### Description

The format of the pixel data in the texture (Read Only).

Use this to determine the format of the texture.

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    // Print the format of a given cubemap.
    public Cubemap cubeMap;

    void Start()
    {
        if (cubeMap != null)
        {
            Debug.Log(cubeMap.format);
        }
        else
        {
            Debug.Log("No cubemap was assigned, please assing one on the inspector.");
        }
    }
}
```
