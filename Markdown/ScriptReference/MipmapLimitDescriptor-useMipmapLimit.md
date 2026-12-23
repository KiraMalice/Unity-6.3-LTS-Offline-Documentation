---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/MipmapLimitDescriptor-useMipmapLimit.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/MipmapLimitDescriptor-useMipmapLimit.html"
source_sha256: 8b0e228f9743bc2855e41c25245db763ce64aec92addd0dc93d112ee23477924
---

# [MipmapLimitDescriptor](MipmapLimitDescriptor.md).useMipmapLimit

## Declaration

```csharp
public bool useMipmapLimit;
```

### Description

Enables or disables the texture using a mipmap limit.

If you set this to `true`, the texture uses one of the following:

- The mipmap limit of [MipmapLimitDescriptor.groupName](MipmapLimitDescriptor-groupName.md).
- The global mipmap limit, if you don't provide a value for `MipmapLimitDescriptor.groupName`.
