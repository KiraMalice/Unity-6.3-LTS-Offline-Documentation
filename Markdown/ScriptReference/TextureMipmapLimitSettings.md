---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/TextureMipmapLimitSettings.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/TextureMipmapLimitSettings.html"
source_sha256: f889a2c9302e479de8a5842bba935a0f32bf74d1ea96a9d16561d8975172ff4b
---

# TextureMipmapLimitSettings

struct in
UnityEngine

/

Implemented in:[UnityEngine.CoreModule](UnityEngine.CoreModule.md)

## Declaration

```csharp

```

### Description

Structure that represents texture mipmap limit settings.

This code example illustrates how to modify [TextureMipmapLimitSettings](TextureMipmapLimitSettings.md) from script.

```csharp
#if UNITY_EDITOR
using UnityEngine;
using UnityEditor;

public class Example : MonoBehaviour
{
    [MenuItem("MyMenu/Modify MyGroup")]
    static void ModifyMyGroup()
    {
        const string textureMipmapLimitGroupName = "MyGroup";
        if (TextureMipmapLimitGroups.HasGroup(textureMipmapLimitGroupName))
        {
            TextureMipmapLimitSettings settings = QualitySettings.GetTextureMipmapLimitSettings(textureMipmapLimitGroupName);

            // For the currently active quality level, this group will now offset the Global Texture Mipmap Limit. (default behavior)
            settings.limitBiasMode = TextureMipmapLimitBiasMode.OffsetGlobalLimit;

            // Drop 1 extra mip. Assuming that the limitBias is now 1 and that the Global Texture Mipmap Limit is 1 as well (for example), then textures assigned to 'MyGroup' drop 2 mips in total.
            settings.limitBias++;

            QualitySettings.SetTextureMipmapLimitSettings(textureMipmapLimitGroupName, settings);
        }
        else
        {
            Debug.LogError($"Failed to modify settings, could not find texture mipmap limit group '{textureMipmapLimitGroupName}'!");
        }
    }
}
#endif
```

Additional resources: [TextureMipmapLimitGroups](TextureMipmapLimitGroups.md), [QualitySettings.GetTextureMipmapLimitSettings](QualitySettings.GetTextureMipmapLimitSettings.md), [QualitySettings.SetTextureMipmapLimitSettings](QualitySettings.SetTextureMipmapLimitSettings.md).

### Properties

| Property | Description |
| --- | --- |
| [limitBias](TextureMipmapLimitSettings-limitBias.md) | The new value to apply on top of the global texture mipmap limit. Can act as an offset (default) or an override to it. |
| [limitBiasMode](TextureMipmapLimitSettings-limitBiasMode.md) | Indicates whether the limitBias functions as an offset to the global texture mipmap limit or, instead, acts as an override to it. |
