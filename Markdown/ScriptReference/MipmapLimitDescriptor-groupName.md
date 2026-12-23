---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/MipmapLimitDescriptor-groupName.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/MipmapLimitDescriptor-groupName.html"
source_sha256: f3907cddcb2fc216eb6743b21d370de9f54d898c6aac710b420d33bbb986bcda
---

# [MipmapLimitDescriptor](MipmapLimitDescriptor.md).groupName

## Declaration

```csharp
public string groupName;
```

### Description

The [TextureMipmapLimitGroup](TextureMipmapLimitGroups.md) to use the mipmap limit of.

The texture uses the mipmap limit of `groupName` if you set [MipmapLimitDescriptor.useMipmapLimit](MipmapLimitDescriptor-useMipmapLimit.md) to `true`.
If no group is provided (either `String.Empty()` or `null`), the texture will use the [global mipmap limit](QualitySettings-globalTextureMipmapLimit.md).  
  
If a group is provided but it has not been defined in the Unity Project (set up in the Project's Quality Settings, or managed via [TextureMipmapLimitGroups](TextureMipmapLimitGroups.md)), the texture also falls back to following the global mipmap limit.
