---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Material-mainTextureScale.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Material-mainTextureScale.html"
source_sha256: b9d24131d977c97454f6b967301ee73b0bb45395d192c7f3fea970e80c921da5
---

# [Material](Material.md).mainTextureScale

[Switch to Manual](../Manual/class-Material.md "Go to Material Component in the Manual")

## Declaration

```csharp
public Vector2 mainTextureScale;
```

### Description

The scale of the main texture.

By default, Unity considers a texture with the property name name `"_MainTex"` to be the main texture. Use the `[MainTexture]` [ShaderLab Properties attribute](../Manual/SL-Properties.md) to make Unity consider a texture with a different property name to be the main texture.  
  
This is the same as calling [Material.GetTextureScale](Material.GetTextureScale.md) or [Material.SetTextureScale](Material.SetTextureScale.md) with the property name of the main texture as a parameter.  
  
Additional resources: [SetTextureScale](Material.SetTextureScale.md), [GetTextureScale](Material.GetTextureScale.md), [ShaderLab: Properties](../Manual/SL-Properties.md), [ShaderPropertyFlags.MainTexture](Rendering.ShaderPropertyFlags.MainTexture.md).

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    Renderer rend;

    void Start()
    {
        rend = GetComponent<Renderer>();
    }

    void Update()
    {
        // Animates main texture scale in a funky way!
        float scaleX = Mathf.Cos(Time.time) * 0.5f + 1;
        float scaleY = Mathf.Sin(Time.time) * 0.5f + 1;
        rend.material.mainTextureScale = new Vector2(scaleX, scaleY);
    }
}
```
