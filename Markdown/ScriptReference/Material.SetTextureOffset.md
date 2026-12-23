---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Material.SetTextureOffset.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Material.SetTextureOffset.html"
source_sha256: 4fc03b87771b721c84e402d691696b5d856d9f054e77a8740fc960f2d1fbd7bf
---

# [Material](Material.md).SetTextureOffset

[Switch to Manual](../Manual/class-Material.md "Go to Material Component in the Manual")

## Declaration

```csharp
public void SetTextureOffset(string name,
Vector2 value);
```

## Declaration

```csharp
public void SetTextureOffset(int nameID,
Vector2 value);
```

### Parameters

| Parameter | Description |
| --- | --- |
| nameID | Property name ID, use [Shader.PropertyToID](Shader.PropertyToID.md) to get it. |
| name | The name of the texture property as defined in the shader. For example: "\_MainTex". |
| value | Texture placement offset. |

### Description

Sets the placement offset of a given texture. The `name` parameter is defined in the shader. This method creates a new Material instance.

Additional resources: [mainTextureOffset](Material-mainTextureOffset.md) property, [GetTextureOffset](Material.GetTextureOffset.md), [SetTexture](Material.SetTexture.md).

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    // Scroll main texture based on time

    float scrollSpeed = 0.5f;
    Renderer rend;

    void Start()
    {
        rend = GetComponent<Renderer> ();
    }

    void Update()
    {
        float offset = Time.time * scrollSpeed;
        rend.material.SetTextureOffset("_TextureName", new Vector2(offset, 0));
    }
}
```
