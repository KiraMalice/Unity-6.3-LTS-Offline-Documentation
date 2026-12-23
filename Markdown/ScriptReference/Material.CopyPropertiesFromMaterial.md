---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Material.CopyPropertiesFromMaterial.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Material.CopyPropertiesFromMaterial.html"
source_sha256: c448e44c4efb88c707f40c9efadd593677c507b5f4b3fa3c7d0c232714256449
---

# [Material](Material.md).CopyPropertiesFromMaterial

[Switch to Manual](../Manual/class-Material.md "Go to Material Component in the Manual")

## Declaration

```csharp
public void CopyPropertiesFromMaterial(Material mat);
```

### Description

Copy properties from other material into this material.

This function copies property values (both serialized and set at runtime), as well as shader keywords, render queue and global illumination flags from the other material. Material's shader is not changed.

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    // Attach this to a gameObject that has a renderer.
    // Copies any property mat has and assigns it to this transform material

    Material mat;

    void Start()
    {
        GetComponent<Renderer> ().material.CopyPropertiesFromMaterial(mat);
    }
}
```
