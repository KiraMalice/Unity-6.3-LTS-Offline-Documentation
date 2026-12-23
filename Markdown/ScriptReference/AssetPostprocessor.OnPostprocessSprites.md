---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AssetPostprocessor.OnPostprocessSprites.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AssetPostprocessor.OnPostprocessSprites.html"
source_sha256: 9ce4f421b6300485fd77d5da076a755be15361e26bbe880ba79719e907d98c2b
---

# [AssetPostprocessor](AssetPostprocessor.md).OnPostprocessSprites(Texture2D, Sprite[])

## Declaration

```csharp

```

### Description

Add this function to a subclass to get a notification when an texture of sprite(s) has completed importing.

For Multiple sprite-mode assets each sprite will be passed in the second argument as an array of sprites.

```csharp
using UnityEngine;
using UnityEditor;

public class Example : AssetPostprocessor
{
    // Increment the version number, when the AssetPostprocessors code/behavior is changed
    static readonly uint k_Version = 0;
    public override uint GetVersion() { return k_Version; }

    void OnPostprocessSprites(Texture2D texture, Sprite[] sprites)
    {
        Debug.Log("Sprites: " + sprites.Length);
    }

    void OnPostprocessTexture(Texture2D texture)
    {
        Debug.Log("Texture2D: (" + texture.width + "x" + texture.height + ")");
    }
}
```
