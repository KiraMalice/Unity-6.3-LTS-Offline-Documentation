---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Texture.IncrementUpdateCount.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Texture.IncrementUpdateCount.html"
source_sha256: 34e3f779ce70693e1c1289227abe450a56420e753abb2a86772742869f3a347a
---

# [Texture](Texture.md).IncrementUpdateCount

## Declaration

```csharp
public void IncrementUpdateCount();
```

### Description

Increment the update counter.

Call this method when you update a Texture from the GPU side, or you want to explicitly increment the counter.

```csharp
using UnityEngine;

public class RenderSomething
{
    RenderTexture m_RT;

    void Awake()
    {
        m_RT = new RenderTexture(512, 512, 0);
    }

    public void Render(Texture source)
    {
        Graphics.Blit(source, m_RT);
        // We updated the render target on the GPU, so increment the update counter
        m_RT.IncrementUpdateCount();
    }
}
```
