---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Renderer-useLightProbes.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Renderer-useLightProbes.html"
source_sha256: cbd10fd2eab92e75a478aaddaa42d40a48c43c52fc19229eb4c808c8f4e6df7d
---

**Method group is Obsolete**

# [Renderer](Renderer.md).useLightProbes

## Declaration

```csharp
Obsolete 

public bool useLightProbes;
```

### Description

Should light probes be used for this Renderer?

If enabled and baked light probes are present in the Scene, an interpolated light probe
will be calculated for this object and set as built-in shader uniform variables.
Surface shaders use this information automatically. To add light probe contribution to
your custom non-surface shaders, use ShadeSH9(worldSpaceNormal) in your vertex or pixel shader.
