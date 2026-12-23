---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/TextureMipmapLimitGroups.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/TextureMipmapLimitGroups.html"
source_sha256: c4b1ac15e5bb2337cd143a4f52f299ddd0deed3248e40b16f035d0101ebbf608
---

# TextureMipmapLimitGroups

class in
UnityEngine

/

Implemented in:[UnityEngine.CoreModule](UnityEngine.CoreModule.md)

## Declaration

```csharp

```

### Description

Script interface for texture mipmap limit groups.

Use this class to add, remove or detect texture mipmap limit groups in C#.  
  
Additional resources: [TextureMipmapLimitSettings](TextureMipmapLimitSettings.md), [QualitySettings.globalTextureMipmapLimit](QualitySettings-globalTextureMipmapLimit.md).

### Static Methods

| Method | Description |
| --- | --- |
| [CreateGroup](TextureMipmapLimitGroups.CreateGroup.md) | (Editor Only) Attempts to create a texture mipmap limit group with the indicated groupName. |
| [GetGroups](TextureMipmapLimitGroups.GetGroups.md) | Retrieves a string array containing the name of all texture mipmap limit groups available in the project. |
| [HasGroup](TextureMipmapLimitGroups.HasGroup.md) | Checks whether a texture mipmap limit group with the indicated groupName exists in the project. This operation fails and throws an exception if groupName is null. |
| [RemoveGroup](TextureMipmapLimitGroups.RemoveGroup.md) | (Editor Only) Attempts to remove a texture mipmap limit group with the indicated groupName. |
