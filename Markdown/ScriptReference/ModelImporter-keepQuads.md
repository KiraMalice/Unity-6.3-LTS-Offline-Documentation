---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ModelImporter-keepQuads.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ModelImporter-keepQuads.html"
source_sha256: 8370ae0f30da7308b1a118d89c84ae6889eafe38b98cc220ea9a87919459cb37
---

# [ModelImporter](ModelImporter.md).keepQuads

## Declaration

```csharp
public bool keepQuads;
```

### Description

If this is true, any quad faces that exist in the mesh data before it is imported are kept as quads instead of being split into two triangles, for the purposes of tessellation. Set this to false to disable this behavior.
