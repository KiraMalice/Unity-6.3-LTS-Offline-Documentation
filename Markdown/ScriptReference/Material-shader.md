---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Material-shader.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Material-shader.html"
source_sha256: e56410fd3894ab8d92f779d7d10a176e377ea43ea3e5e062691275b528bbf1da
---

# [Material](Material.md).shader

[Switch to Manual](../Manual/class-Material.md "Go to Material Component in the Manual")

## Declaration

```csharp
public Shader shader;
```

### Description

The shader used by the material.

Additional resources: [Shader.Find](Shader.Find.md) method, [Materials](../Manual/Materials.md), [ShaderLab documentation](../Manual/Shaders.md).

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    // Toggle between Diffuse and Transparent/Diffuse shaders
    // when space key is pressed

    Shader shader1;
    Shader shader2;
    Renderer rend;


    void Start()
    {
        rend = GetComponent<Renderer> ();
        shader1 = Shader.Find("Diffuse");
        shader2 = Shader.Find("Transparent/Diffuse");
    }

    void Update()
    {
        if (Input.GetButtonDown("Jump"))
        {
            if (rend.material.shader == shader1)
            {
                rend.material.shader = shader2;
            }
            else
            {
                rend.material.shader = shader1;
            }
        }
    }
}
```
