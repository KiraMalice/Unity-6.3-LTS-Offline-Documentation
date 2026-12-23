---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Texture-height.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Texture-height.html"
source_sha256: e28288fc77104a8adf79a14d8222ec4e4294eb9bdae13abbff4dd616882fafda
---

# [Texture](Texture.md).height

## Declaration

```csharp
public int height;
```

### Description

Height of the Texture in pixels.

This value is the height of the Texture at the highest resolution that [PlayerSettings.mipStripping](PlayerSettings-mipStripping.md) allows.  
  
In the Unity Editor, this returns the height of the Texture at full resolution.  
  
At run time, if [PlayerSettings.mipStripping](PlayerSettings-mipStripping.md) is disabled, this returns the height of the Texture at full resolution. If [PlayerSettings.mipStripping](PlayerSettings-mipStripping.md) is enabled, this returns the height of the Texture at the highest resolution that has not been stripped.  
   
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
