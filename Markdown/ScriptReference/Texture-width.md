---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Texture-width.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Texture-width.html"
source_sha256: 2e058cfab0bf6836b568bb4ac82636b6d67a84cfd46c58424de3458185ded8fd
---

# [Texture](Texture.md).width

## Declaration

```csharp
public int width;
```

### Description

Width of the Texture in pixels.

This value is the width of the Texture at the highest resolution that [PlayerSettings.mipStripping](PlayerSettings-mipStripping.md) allows.  
  
In the Unity Editor, this returns the width of the Texture at full resolution.  
  
At run time, if [PlayerSettings.mipStripping](PlayerSettings-mipStripping.md) is disabled, this returns the width of the Texture at full resolution. If [PlayerSettings.mipStripping](PlayerSettings-mipStripping.md) is enabled, this returns the width of the Texture at the highest resolution that has not been stripped.  
   
Additional resources: [QualitySettings.globalTextureMipmapLimit](QualitySettings-globalTextureMipmapLimit.md), [PlayerSettings.mipStripping](PlayerSettings-mipStripping.md).

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    // Print Texture size to the Console
    Texture Texture;
    void Start()
    {
        print("Size is " + Texture.width + " by " + Texture.height);
    }
}
```
