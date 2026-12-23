---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/TextureMipmapLimitGroups.HasGroup.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/TextureMipmapLimitGroups.HasGroup.html"
source_sha256: b988f6d3bae4eb5957c1dd86408e198a15eac80d042627994e4a430de5c5aed8
---

# [TextureMipmapLimitGroups](TextureMipmapLimitGroups.md).HasGroup

## Declaration

```csharp
public static bool HasGroup(string groupName);
```

### Parameters

| Parameter | Description |
| --- | --- |
| groupName | Name of the texture mipmap limit group to verify. |

### Returns

**bool**
Returns `true` if a texture mipmap limit group named `groupName` exists in the project. If that is not the case, returns `false`.

### Description

Checks whether a texture mipmap limit group with the indicated `groupName` exists in the project. This operation fails and throws an exception if `groupName` is null.

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    // Checks if the texture mipmap limit group "MyGroup" exists in the project and prints a message to the Unity Console.
    void Start()
    {
        const string textureMipmapLimitGroupName = "MyGroup";
        bool myGroupExists = TextureMipmapLimitGroups.HasGroup(textureMipmapLimitGroupName);
        Debug.Log($"Texture mipmap limit group '{textureMipmapLimitGroupName}' {(myGroupExists ? "exists" : "does not exist")} in this project.");
    }
}
```

Additional resources: [CreateGroup](TextureMipmapLimitGroups.CreateGroup.md), [RemoveGroup](TextureMipmapLimitGroups.RemoveGroup.md).
