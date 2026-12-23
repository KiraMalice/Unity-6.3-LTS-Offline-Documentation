---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ParticleSystem.TextureSheetAnimationModule.AddSprite.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ParticleSystem.TextureSheetAnimationModule.AddSprite.html"
source_sha256: 053cac94e949848aa5b47e95be218458a66692a7251f2220c8eb2288a5c891e4
---

# [ParticleSystem.TextureSheetAnimationModule](ParticleSystem.TextureSheetAnimationModule.md).AddSprite

[Switch to Manual](../Manual/class-ParticleSystem.md "Go to ParticleSystem Component in the Manual")

## Declaration

```csharp
public void AddSprite(Sprite sprite);
```

### Parameters

| Parameter | Description |
| --- | --- |
| sprite | The Sprite to be added. |

### Description

Add a new Sprite.

Additional resources: [ParticleSystem.TextureSheetAnimationModule.RemoveSprite](ParticleSystem.TextureSheetAnimationModule.RemoveSprite.md).

```csharp
using UnityEngine;
using System.Collections;

[RequireComponent(typeof(ParticleSystem))]
public class ExampleClass : MonoBehaviour
{
    private ParticleSystem ps;
    private Sprite sprite;

    void Start()
    {
        ps = GetComponent<ParticleSystem>();

        sprite = Sprite.Create(Texture2D.whiteTexture, new Rect(0, 0, 1, 1), Vector2.zero);

        var textureSheetAnimation = ps.textureSheetAnimation;
        textureSheetAnimation.enabled = true;
        textureSheetAnimation.mode = ParticleSystemAnimationMode.Sprites;
        textureSheetAnimation.AddSprite(sprite);
    }
}
```
