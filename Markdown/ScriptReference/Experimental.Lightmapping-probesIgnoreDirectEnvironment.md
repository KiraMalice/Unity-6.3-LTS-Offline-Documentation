---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Experimental.Lightmapping-probesIgnoreDirectEnvironment.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Experimental.Lightmapping-probesIgnoreDirectEnvironment.html"
source_sha256: 5880c4042feb34a8bd321607551c43fa1a77908c452fb1bae8252877640eb1ad
---

**Experimental**: this API is experimental and might be changed or removed in the future.

# [Lightmapping](Experimental.Lightmapping.md).probesIgnoreDirectEnvironment

## Declaration

```csharp
public static bool probesIgnoreDirectEnvironment;
```

### Description

If enabled ignores the direct contribution from the environment lighting in baked probes.

This feature is useful in combination with custom shaders where the sky contribution is added directly in the shader. This way various per pixel sky occlusion techniques can be integrated.
