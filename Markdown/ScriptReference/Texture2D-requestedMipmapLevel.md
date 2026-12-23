---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Texture2D-requestedMipmapLevel.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Texture2D-requestedMipmapLevel.html"
source_sha256: f2fe8afd9a03c519206bfadd86abf196130520d8e2f0686b625921681e221ef1
---

# [Texture2D](Texture2D.md).requestedMipmapLevel

## Declaration

```csharp
public int requestedMipmapLevel;
```

### Description

The mipmap level to load.

By default, the mipmap streaming system selects which mipmap to load based on the position of all Cameras. Setting this field forces a specific mipmap to be loaded and overrides the mipmap streaming system. The mipmap level can still be modified by budgeting memory. Use the [streamingMipmapsPriority](Texture2D-streamingMipmapsPriority.md) property to increase the chance of a particular Texture mipmap level being selected by the mipmap streaming system. The requested level is unaffected by [minimumMipmapLevel](Texture2D-minimumMipmapLevel.md)  
  
 The value of `requestedMipmapLevel` is an exact mipmap level that ranges from 0 to the maximum mipmap level of the specific texture, or the **Max Level Reduction** value if that's lower. 0 is the highest resolution mipmap level.  
  
 The following example pins a texture to a specific requested mipmap level while the component is enabled, then hands control back to mipmap streaming when the component is disabled.

```csharp
using UnityEngine;

public class PinRequestedMipmapLevel : MonoBehaviour
{
    // Avoid pinning the same texture multiple times.
    public Texture2D texture;

    // 0 is the highest-resolution mipmap level; higher values are lower resolution.
    public int mipmapLevel;

    void OnEnable()
    {
        // Request a specific mipmap level to load, overriding mipmap streaming.
        if (texture != null)
            texture.requestedMipmapLevel = mipmapLevel;
    }

    void OnDisable()
    {
        // Let mipmap streaming choose the level again.
        if (texture != null)
            texture.ClearRequestedMipmapLevel();
    }
}
```

Additional resources: [ClearRequestedMipmapLevel](Texture2D.ClearRequestedMipmapLevel.md), [minimumMipmapLevel](Texture2D-minimumMipmapLevel.md).
