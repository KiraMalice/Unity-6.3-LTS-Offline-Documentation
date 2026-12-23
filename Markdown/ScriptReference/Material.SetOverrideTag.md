---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Material.SetOverrideTag.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Material.SetOverrideTag.html"
source_sha256: 071192f848a23ff87fcc394aee55f82681960991d282cf7c325e5048c59ddecb
---

# [Material](Material.md).SetOverrideTag

[Switch to Manual](../Manual/class-Material.md "Go to Material Component in the Manual")

## Declaration

```csharp
public void SetOverrideTag(string tag,
string val);
```

### Parameters

| Parameter | Description |
| --- | --- |
| tag | Name of the tag to set. |
| val | Name of the value to set. Empty string to clear the override flag. |

### Description

Sets an override tag/value on the material.

Will set a tag/value on the material that overrides the value of said tag from the shader. This can be used to make sure replacement shaders (such as rendering DepthNormals) work even if the original shader only supports a certain render type. For example if a shader only supports a specific render type but renders in many ways using keywords, SetOverrideTag can be used fom a custom material inspector to ensure that the material renders correctly even if the shader is replaced.
Note that overriding the LightMode tag has no effect.

```csharp
using UnityEngine;

public static class MaterialUtils
{
    public enum BlendMode
    {
         Opaque,
         Cutout,
         Fade,
         Transparent
    }

    public static void SetupBlendMode(Material material, BlendMode blendMode)
    {
        switch (blendMode)
        {
            case BlendMode.Opaque:
                material.SetOverrideTag("RenderType", "");
                material.DisableKeyword("_ALPHATEST_ON");
                material.renderQueue = -1;
                break;
            case BlendMode.Cutout:
                material.SetOverrideTag("RenderType", "TransparentCutout");
                material.EnableKeyword("_ALPHATEST_ON");
                material.renderQueue = 2450;
                break;
        }
    }
}
```
