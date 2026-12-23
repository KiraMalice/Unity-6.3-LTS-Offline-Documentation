---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Material-mainTexture.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Material-mainTexture.html"
source_sha256: 41c3ab5caa8c2f4cd5ee31aa6912b23c7c5fde5aef613191dea89c5cb88cc6e1
---

# [Material](Material.md).mainTexture

[Switch to Manual](../Manual/class-Material.md "Go to Material Component in the Manual")

## Declaration

```csharp
public Texture mainTexture;
```

### Description

The main texture.

By default, Unity considers a texture with the property name `"_MainTex"` to be the main texture. Use the `[MainTexture]` [ShaderLab Properties attribute](../Manual/SL-Properties.md) to make Unity consider a texture with a different property name to be the main texture.
When the main texture is set using the `[MainTexture]` attribute, it is not visible in the Game view when you use the texture streaming [debugging view mode](../Manual/TextureStreaming-analyze.md) or a custom debug tool.  
  
This is the same as calling [Material.GetTexture](Material.GetTexture.md) or [Material.SetTexture](Material.SetTexture.md) with the property name of the main texture as a parameter.  
  
Additional resources: [SetTexture](Material.SetTexture.md), [GetTexture](Material.GetTexture.md), [ShaderLab: Properties](../Manual/SL-Properties.md), [ShaderPropertyFlags.MainTexture](Rendering.ShaderPropertyFlags.MainTexture.md).

```csharp
// Change main texture each changeInterval/
// seconds from the texture array defined in the inspector.

using UnityEngine;
using System.Collections;

public class ExampleClass : MonoBehaviour
{
    public Texture[] textures;
    public float changeInterval = 0.33F;
    public Renderer rend;

    void Start()
    {
        rend = GetComponent<Renderer>();
    }

    void Update()
    {
        if (textures.Length == 0)
            return;

        int index = Mathf.FloorToInt(Time.time / changeInterval);
        index = index % textures.Length;
        rend.material.mainTexture = textures[index];
    }
}
```
