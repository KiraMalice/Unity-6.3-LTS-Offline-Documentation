---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ParticleSystemAnimationMode.Sprites.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ParticleSystemAnimationMode.Sprites.html"
source_sha256: e1def1bf8b16c25131ce4d57c516d8aa2cc6be7175e2fac77e2894c16128e906
---

# [ParticleSystemAnimationMode](ParticleSystemAnimationMode.md).Sprites

## Declaration

```csharp

```

### Description

Use a list of sprites to construct a sequence of animation frames.

Defines the sprites that are added to Texture Sheet Animation.  
  
Additional resources: [ParticleSystemAnimationMode.Grid](ParticleSystemAnimationMode.Grid.md)

```csharp
using UnityEngine;

// A particle sprite example.
// The gameobject this script is attached to must have the
// ParticleSystem attached.  The TextureSheetAnimation mode
// is set to Sprites.  This script adds a single texture to
// the ParticleSystem.

[RequireComponent(typeof(ParticleSystem))]
public class ExampleClass : MonoBehaviour
{
    public Texture2D tex;
    private ParticleSystem ps;
    private Sprite sprite;

    void Start()
    {
        ps = GetComponent<ParticleSystem>();
        sprite = Sprite.Create(tex, new Rect(0.0f, 0.0f, tex.width, tex.height), Vector2.zero);

        var textureSheetAnimation = ps.textureSheetAnimation;
        textureSheetAnimation.enabled = true;
        textureSheetAnimation.mode = ParticleSystemAnimationMode.Sprites;
        textureSheetAnimation.AddSprite(sprite);
    }
}
```
