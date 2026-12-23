---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.CommandBuffer.ClearRandomWriteTargets.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.CommandBuffer.ClearRandomWriteTargets.html"
source_sha256: 6b0472c0235e09de3e4781300c462d136ae248000786a0543ef013cc8cbb8197
---

# [CommandBuffer](Rendering.CommandBuffer.md).ClearRandomWriteTargets

## Declaration

```csharp
public void ClearRandomWriteTargets();
```

### Description

Unset random write targets for [Shader Model 4.5](../Manual/SL-ShaderCompileTargets.md) level pixel shaders.

This function unsets any "random write" targets that were previously set with [SetRandomWriteTarget](Rendering.CommandBuffer.SetRandomWriteTarget.md).
