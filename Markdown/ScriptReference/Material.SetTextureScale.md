---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Material.SetTextureScale.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Material.SetTextureScale.html"
source_sha256: 7a878e1e9d718bd71414720342886234dd2d76ca2a105536de173de8799b0926
---

# [Material](Material.md).SetTextureScale

[Switch to Manual](../Manual/class-Material.md "Go to Material Component in the Manual")

## Declaration

```csharp
public void SetTextureScale(string name,
Vector2 value);
```

## Declaration

```csharp
public void SetTextureScale(int nameID,
Vector2 value);
```

### Parameters

| Parameter | Description |
| --- | --- |
| nameID | Property name ID, use [Shader.PropertyToID](Shader.PropertyToID.md) to get it. |
| name | Property name, e.g. "\_MainTex". |
| value | Texture placement scale. |

### Description

Sets the placement scale of texture `propertyName`.

Additional resources: [mainTextureScale](Material-mainTextureScale.md) property, [GetTextureScale](Material.GetTextureScale.md), [SetTexture](Material.SetTexture.md).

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
        // Animates main texture scale in a funky way!
        float scaleX = Mathf.Cos(Time.time) * 0.5f + 1;
        float scaleY = Mathf.Sin(Time.time) * 0.5f + 1;
        rend.material.SetTextureScale("_MainTex", new Vector2(scaleX, scaleY));
    }
}
```
