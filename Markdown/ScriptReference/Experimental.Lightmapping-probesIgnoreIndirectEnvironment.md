---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Experimental.Lightmapping-probesIgnoreIndirectEnvironment.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Experimental.Lightmapping-probesIgnoreIndirectEnvironment.html"
source_sha256: 3c849b683cff72cbb45a15f271e89bfcdc6df2fdd72ff6cf86145309871b05ee
---

**Experimental**: this API is experimental and might be changed or removed in the future.

# [Lightmapping](Experimental.Lightmapping.md).probesIgnoreIndirectEnvironment

## Declaration

```csharp
public static bool probesIgnoreIndirectEnvironment;
```

### Description

If enabled ignores the indirect contribution from the environment lighting in baked probes.

This feature is useful in combination with custom shaders where the sky contribution is added directly in the shader. This way various per pixel sky occlusion techniques can be integrated. NOTE: Works only with the GPU Lightmapper.
