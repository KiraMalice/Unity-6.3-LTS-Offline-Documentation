---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Sprite-texture.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Sprite-texture.html"
source_sha256: b14c5868a765c217271c8f2cd5889b831ef0377cb91661f31cda1c614dd49802
---

# [Sprite](Sprite.md).texture

[Switch to Manual](../Manual/class-Sprite.md "Go to Sprite Component in the Manual")

## Declaration

```csharp
public Texture2D texture;
```

### Description

Get the reference to the used Texture. If packed this will point to the atlas, if not packed will point to the source Sprite.

This only returns the Texture the Sprite is currently using. You cannot change the Texture using this.

```csharp
//Attach this script to a Sprite GameObject. Make sure it has a SpriteRenderer component (should have by default)
//Next, attach a second Sprite in the Inspector window of your first Sprite GameObject

using UnityEngine;

public class Example : MonoBehaviour
{
    SpriteRenderer m_SpriteRenderer;
    public Sprite m_Sprite;

    void Start()
    {
        //Fetch the SpriteRenderer of the Sprite
        m_SpriteRenderer = GetComponent<SpriteRenderer>();
        //Output the current Texture of the Sprite (this returns the source Sprite if the Texture isn't packed)
        Debug.Log("Texture 1 : " + m_SpriteRenderer.sprite.texture);
    }

    void Update()
    {
        //Press Space key to change the Sprite to the Sprite you attach in the Inspector
        if (Input.GetKeyDown(KeyCode.Space))
        {
            //Change the Sprite
            m_SpriteRenderer.sprite = m_Sprite;
            //Output the Texture of the new Sprite (this returns the source Sprite if the Texture isn't packed)
            Debug.Log("Texture 2 : " + m_SpriteRenderer.sprite.texture);
        }
    }
}
```
