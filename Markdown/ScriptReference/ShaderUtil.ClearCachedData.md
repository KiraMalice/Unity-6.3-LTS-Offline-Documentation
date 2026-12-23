---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ShaderUtil.ClearCachedData.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ShaderUtil.ClearCachedData.html"
source_sha256: 083c9bccc0a3238e3d2700c8ed5ea72149136aa2cccc093f6c7694c10f8b46a7
---

# [ShaderUtil](ShaderUtil.md).ClearCachedData

## Declaration

```csharp
public static void ClearCachedData(Shader s);
```

### Description

Clears all internally-cached data that was generated for the given shader, such as errors and compilation info.

This happens automatically on import for shader assets but should be called for programmatically-generated shaders to clear old data before calling [UpdateShaderAsset](ShaderUtil.UpdateShaderAsset.md).
