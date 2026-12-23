---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/SpriteRenderer-size.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/SpriteRenderer-size.html"
source_sha256: 3c487deba3ed3a6b11cb7247533e0b6e9871a807164318f098a7abd6eebba416
---

# [SpriteRenderer](SpriteRenderer.md).size

## Declaration

```csharp
public Vector2 size;
```

### Description

Property to set or get the size to render when the [SpriteRenderer.drawMode](SpriteRenderer-drawMode.md) is set to [SpriteDrawMode.Sliced](SpriteDrawMode.Sliced.md) or [SpriteDrawMode.Tiled](SpriteDrawMode.Tiled.md).

Assigning a Sprite to [SpriteRenderer.sprite](SpriteRenderer-sprite.md) when it is null will also set the [SpriteRenderer.size](SpriteRenderer-size.md) value to the Sprite's width and height.

```csharp
using UnityEngine;

public class ExampleClass : MonoBehaviour
{
    private Rigidbody2D rb;
    private SpriteRenderer sprRend;

    void Awake()
    {
        sprRend = gameObject.AddComponent<SpriteRenderer>() as SpriteRenderer;
        sprRend.drawMode = SpriteDrawMode.Sliced;

        rb = gameObject.AddComponent<Rigidbody2D>() as Rigidbody2D;
        rb.bodyType = RigidbodyType2D.Kinematic;
    }

    void Start()
    {
        gameObject.GetComponent<SpriteRenderer>().sprite = Resources.Load<Sprite>("image256x128");
        gameObject.transform.Translate(0.0f, 0.0f, 0.0f);
    }

    void Update()
    {
        //Press the Space key to increase the size of the sprite
        if (Input.GetKey(KeyCode.Space))
        {
            sprRend.size += new Vector2(0.05f, 0.01f);
            Debug.Log("Sprite size: " + sprRend.size.ToString("F2"));
        }
    }
}
```
