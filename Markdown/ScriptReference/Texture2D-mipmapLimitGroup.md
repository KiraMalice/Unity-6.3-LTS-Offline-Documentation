---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Texture2D-mipmapLimitGroup.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Texture2D-mipmapLimitGroup.html"
source_sha256: b3f63b47c0bf94d798bdb6649afd3c2135e5137d2f5fabb0191f2c8b1514405e
---

# [Texture2D](Texture2D.md).mipmapLimitGroup

## Declaration

```csharp
public string mipmapLimitGroup;
```

### Description

The name of the texture mipmap limit group that this texture is associated with. (Read Only)

If this texture has a mipmap limit group assignment, this texture respects the [TextureMipmapLimitSettings](TextureMipmapLimitSettings.md) of that group. If this texture does not have a group assignment, or the indicated group does not exist, this texture takes the [QualitySettings.globalTextureMipmapLimit](QualitySettings-globalTextureMipmapLimit.md) instead. If you construct or import this texture, assign it to a mipmap limit group that does not yet exist, then create that mipmap limit group, this texture respects the [TextureMipmapLimitSettings](TextureMipmapLimitSettings.md) of that new group.  
  
Set this property in the constructor or in the texture importer, because you cannot set this property after creating the texture.
If the texture has no mipmaps, this property has no effect.  
  
This code example demonstrates how to set this property in both the Texture2D constructor and AssetPostprocessor.

```csharp
using UnityEngine;
using UnityEngine.Experimental.Rendering;
#if UNITY_EDITOR
using UnityEditor;
#endif

public class ExampleScript : MonoBehaviour
{
    void Start()
    {
        const int size = 32;
        Texture2D scriptTexture = new Texture2D(size, size, GraphicsFormat.R8G8B8A8_SRGB, Texture.GenerateAllMips, "MyGroup", TextureCreationFlags.MipChain);
        Debug.Log($"mipmapLimitGroup has been set to '{scriptTexture.mipmapLimitGroup}' on the script texture!");
    }
}

#if UNITY_EDITOR
public class ExampleImporter : AssetPostprocessor
{
    void OnPreprocessTexture()
    {
        if (assetPath.Contains("_MyGroup"))
        {
            TextureImporter textureImporter = (TextureImporter)assetImporter;
            textureImporter.mipmapLimitGroupName = "MyGroup";
        }
    }
}
#endif
```

Additional resources: [TextureMipmapLimitGroups](TextureMipmapLimitGroups.md), [TextureImporter.mipmapLimitGroupName](TextureImporter-mipmapLimitGroupName.md).
