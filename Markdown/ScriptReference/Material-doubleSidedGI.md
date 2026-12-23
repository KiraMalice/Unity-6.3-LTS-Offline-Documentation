---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Material-doubleSidedGI.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Material-doubleSidedGI.html"
source_sha256: 9479d5b42da323f48e845266f741d4033c60c1f97c81e892f4386930384c43ca
---

# [Material](Material.md).doubleSidedGI

[Switch to Manual](../Manual/class-Material.md "Go to Material Component in the Manual")

## Declaration

```csharp
public bool doubleSidedGI;
```

### Description

Gets and sets whether the Double Sided Global Illumination setting is enabled for this material.

When enabled, the lightmapper accounts for both sides of the geometry when calculating Global Illumination. Backfaces are not rendered or added to lightmaps, but get treated as valid when seen from other objects. When using the Progressive Lightmapper backfaces bounce light using the same emission and albedo as frontfaces.
(Currently this setting is only available when baking with the Progressive Lightmapper backend.)
