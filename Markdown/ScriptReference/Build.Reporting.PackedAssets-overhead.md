---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Build.Reporting.PackedAssets-overhead.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Build.Reporting.PackedAssets-overhead.html"
source_sha256: 1f732f138ecbde7da12c4e5edd76f29625ef2bdce1f0791da1e2d1dc903a2194
---

# [PackedAssets](Build.Reporting.PackedAssets.md).overhead

## Declaration

```csharp
public ulong overhead;
```

### Description

The size of the header section of the referenced file.

Some file formats have no header, in which case this returns zero.
