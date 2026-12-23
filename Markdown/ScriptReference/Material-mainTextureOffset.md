---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Material-mainTextureOffset.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Material-mainTextureOffset.html"
source_sha256: 2af9375ba8366a4fc8daae7eb2e2e9bf808d14131b2c9cfff8c17f8fab31c436
---

# [Material](Material.md).mainTextureOffset

[Switch to Manual](../Manual/class-Material.md "Go to Material Component in the Manual")

## Declaration

```csharp
public Vector2 mainTextureOffset;
```

### Description

Defines the UV offset for the main texture in the Material. This property adjusts the position of the texture mapping on a Mesh surface relative to its UV coordinates.

By default, Unity considers a texture with the property name `"_MainTex"` to be the main texture. Use the `[MainTexture]` [ShaderLab Properties attribute](../Manual/SL-Properties.md) to make Unity consider a texture with a different property name to be the main texture.  
  
This property is equivalent to calling [Material.GetTextureOffset](Material.GetTextureOffset.md) or [Material.SetTextureOffset](Material.SetTextureOffset.md) with main texture name as an argument. To modify the offset of other textures in the Material, use the equivalent methods with their respective property names.

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    // Scroll the main texture based on time

    float scrollSpeed = 0.5f;
    Renderer rend;

    void Start()
    {
        rend = GetComponent<Renderer> ();
    }

    void Update()
    {
        float offset = Time.time * scrollSpeed;
        rend.material.mainTextureOffset = new Vector2(offset, 0);
    }
}
```
