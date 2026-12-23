---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.SphericalHarmonicsL2.Index_operator.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.SphericalHarmonicsL2.Index_operator.html"
source_sha256: b5c98da9f0f3fb15e49ef0c23c00507748b9f67b54a83dba8f3ef83b5e3f308d
---

# [SphericalHarmonicsL2](Rendering.SphericalHarmonicsL2.md).this[int,int]

## Declaration

```csharp
public float this[int,int];
```

### Description

Access individual SH coefficients.

This indexer accesses the spherical harmonics coefficients with two values. The first value is an RGB color channel index between 0 and 2. The second value is an index between 0 and 8 that combines the degree and order of the spherical harmonics in this order: the single 0th degree term, the three 1st degree terms, the five 2nd degree terms.
