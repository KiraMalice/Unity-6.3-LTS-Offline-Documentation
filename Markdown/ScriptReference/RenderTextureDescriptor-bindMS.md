---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/RenderTextureDescriptor-bindMS.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/RenderTextureDescriptor-bindMS.html"
source_sha256: d692eee3113f1fcd69605b7fa0a90578bfd6766abc821677f78f2d82eddca1be
---

# [RenderTextureDescriptor](RenderTextureDescriptor.md).bindMS

## Declaration

```csharp
public bool bindMS;
```

### Description

If true and [msaaSamples](RenderTextureDescriptor-msaaSamples.md) is greater than 1, the render texture will not be resolved by default. Use this if the render texture needs to be bound as a multisampled texture in a shader.
