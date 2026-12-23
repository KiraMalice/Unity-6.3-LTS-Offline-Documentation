---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Shader-isSupported.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Shader-isSupported.html"
source_sha256: f7acec824f59bfb7374ab3cc726e3b3c6aeebb581a63cbd4b7b726f1cce08310
---

# [Shader](Shader.md).isSupported

[Switch to Manual](../Manual/class-Shader.md "Go to Shader Component in the Manual")

## Declaration

```csharp
public bool isSupported;
```

### Description

Can this shader run on the end-users graphics card? (Read Only)

Returns true if the shader itself or any fallbacks setup in the shader are supported.
Most often you use this when implementing special effects.

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    void Start()
    {
        // Disable renderer if material's shader is not supported
        Renderer rend = GetComponent<Renderer>();

        if (!rend.material.shader.isSupported)
        {
            rend.enabled = false;
        }
    }
}
```

Additional resources: [Material](Material.md) class, [ShaderLab documentation](../Manual/Shaders.md).
