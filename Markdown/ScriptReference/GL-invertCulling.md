---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/GL-invertCulling.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/GL-invertCulling.html"
source_sha256: 9da9707afd270f3b9bb2c63db89c0bdf2bf285d267de7ccbb11cc55d585aa8c1
---

# [GL](GL.md).invertCulling

## Declaration

```csharp
public static bool invertCulling;
```

### Description

Select whether to invert the backface culling (true) or not (false).

This flag can "flip" the culling mode of all rendered objects. Major use case: rendering reflections for mirrors, water etc. Since virtual camera for rendering the reflection is mirrored, the culling order has to be inverted. You can see how the Water script in Effects standard package does that.

```csharp
// When attached to the camera, this script
// will make all rendering be flipped "inside out",
// i.e. back faces of objects will be rendered instead
// of front faces.
using UnityEngine;

[ExecuteInEditMode]
public class ExampleScript : MonoBehaviour
{
    private bool oldCulling;
    public void OnPreRender()
    {
        oldCulling = GL.invertCulling;
        GL.invertCulling = true;
    }

    public void OnPostRender()
    {
        GL.invertCulling = oldCulling;
    }
}
```
