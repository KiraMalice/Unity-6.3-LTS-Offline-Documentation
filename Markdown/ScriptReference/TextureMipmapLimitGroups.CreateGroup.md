---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/TextureMipmapLimitGroups.CreateGroup.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/TextureMipmapLimitGroups.CreateGroup.html"
source_sha256: 83183cfe1594ddcab3db31d5174d4526c7733eb7b1e17455eac67942fc9df084
---

# [TextureMipmapLimitGroups](TextureMipmapLimitGroups.md).CreateGroup

## Declaration

```csharp
public static void CreateGroup(string groupName);
```

### Parameters

| Parameter | Description |
| --- | --- |
| groupName | Name of the new texture mipmap limit group. |

### Description

(Editor Only) Attempts to create a texture mipmap limit group with the indicated `groupName`.

This operation fails and throws an exception if `groupName` is null/empty or a texture mipmap limit group with the same name already exists. If no other group with the same name exists, Unity creates the new group across all quality levels. By default, the new group mirrors the global texture mipmap limit.  
  
If Unity creates the new group successfully, textures previously bound to `groupName` stop using [QualitySettings.globalTextureMipmapLimit](QualitySettings-globalTextureMipmapLimit.md) as a fallback and begin respecting the new group's [TextureMipmapLimitSettings](TextureMipmapLimitSettings.md) instead.

```csharp
#if UNITY_EDITOR
using UnityEngine;
using UnityEditor;

public class Example : MonoBehaviour
{
    // Attempts to create a texture mipmap limit group with the name "MyGroup", as long as it doesn't exist already.
    [MenuItem("MyMenu/Create MipmapLimitGroup")]
    static void CreateMyGroup()
    {
        const string textureMipmapLimitGroup = "MyGroup";
        if (!TextureMipmapLimitGroups.HasGroup(textureMipmapLimitGroup))
        {
            TextureMipmapLimitGroups.CreateGroup(textureMipmapLimitGroup);
        }
        else
        {
            Debug.LogError($"Cannot create new texture mipmap limit group '{textureMipmapLimitGroup}', it already exists!");
        }
    }
}
#endif
```

Additional resources: [HasGroup](TextureMipmapLimitGroups.HasGroup.md), [RemoveGroup](TextureMipmapLimitGroups.RemoveGroup.md).
