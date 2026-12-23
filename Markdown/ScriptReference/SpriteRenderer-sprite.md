---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/SpriteRenderer-sprite.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/SpriteRenderer-sprite.html"
source_sha256: 66c49013a1561023501359a2c9accdc3b65d5b61fdfcfa1246da14dd181b231a
---

# [SpriteRenderer](SpriteRenderer.md).sprite

## Declaration

```csharp
public Sprite sprite;
```

### Description

The Sprite to render.

The [SpriteRenderer](SpriteRenderer.md) component will render the assigned Sprite.sprite
sprite. The rendered sprite can be changed by specifying a different
sprite in the [sprite](SpriteRenderer-sprite.md) variable.

```csharp
// Example that loads sprites from a texture in the Resources folder
// and allows them to be chosen by the selection button.

using UnityEngine;

public class ExampleClass : MonoBehaviour
{
    private string spriteNames = "part_explosion";
    private Rect buttonPos;
    private int spriteVersion = 0;
    private SpriteRenderer spriteR;
    private Sprite[] sprites;

    void Start()
    {
        buttonPos = new Rect(10.0f, 10.0f, 150.0f, 50.0f);
        spriteR = gameObject.GetComponent<SpriteRenderer>();
        sprites = Resources.LoadAll<Sprite>(spriteNames);
    }

    void OnGUI()
    {
        if (GUI.Button(buttonPos, "Choose next sprite"))
        {
            spriteVersion += 1;
            if (spriteVersion > 3)
                spriteVersion = 0;
            spriteR.sprite = sprites[spriteVersion];
        }
    }
}
```
