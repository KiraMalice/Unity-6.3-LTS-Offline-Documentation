---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Material.CopyMatchingPropertiesFromMaterial.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Material.CopyMatchingPropertiesFromMaterial.html"
source_sha256: 9738e431070a1ce3f67c29f08749378fdf6556c8d2a854016604bb89ef264dee
---

# [Material](Material.md).CopyMatchingPropertiesFromMaterial

[Switch to Manual](../Manual/class-Material.md "Go to Material Component in the Manual")

## Declaration

```csharp
public void CopyMatchingPropertiesFromMaterial(Material mat);
```

### Parameters

| Parameter | Description |
| --- | --- |
| mat | The [Material](Material.md) to copy from. |

### Description

Copies properties, keyword states and settings from `mat` to this material, but only if they exist in both materials.

This method copies the following properties if they exist in both materials:

- Serialized material properties.
- Keyword states, if the keywords exist in both shaders.
- Material settings: [Material.doubleSidedGI](Material-doubleSidedGI.md), [Material.enableInstancing](Material-enableInstancing.md), [Material.renderQueue](Material-renderQueue.md) and [Material.globalIlluminationFlags](Material-globalIlluminationFlags.md).

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    // Attach this script to a GameObject that has a renderer.
    // Copies any property from mat and assigns it to this transform's material, if the property exists in both materials.

    Material mat;

    void Start()
    {
        GetComponent<Renderer>().material.CopyMatchingPropertiesFromMaterial(mat);
    }
}
```
