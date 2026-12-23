---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/MipmapLimitDescriptor-ctor.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/MipmapLimitDescriptor-ctor.html"
source_sha256: b03708cbc53edc647b1829346a60cf744eb04352bd69b70121316d1de870bcdf
---

# MipmapLimitDescriptor Constructor

## Declaration

```csharp
public MipmapLimitDescriptor(bool useMipmapLimit,
string groupName);
```

### Parameters

| Parameter | Description |
| --- | --- |
| useMipmapLimit | Enable or disable mipmap limit effects for a Texture. |
| groupName | The [TextureMipmapLimitGroup](TextureMipmapLimitGroups.md) to use the mipmap limit of. |

### Description

Creates a new MipmapLimitDescriptor.

Use a `MipmapLimitDescriptor` to determine whether a texture uses a mipmap limit when you create the texture using a constructor.
If you create a texture using a script, the texture doesn't use mipmap limits by default.
The texture uses the mipmap limit of `groupName` if you set `useMipmapLimit` to `true`. If the group is not defined (either `null` or an empty string), the texture falls back to following the global mipmap limit.  
  
The texture also uses the global mipmap limit if the group is not known by the Editor.  
  
Additional resources:: [TextureMipmapLimitGroups](TextureMipmapLimitGroups.md).
