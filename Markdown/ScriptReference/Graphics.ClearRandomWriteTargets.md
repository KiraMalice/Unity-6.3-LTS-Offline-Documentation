---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Graphics.ClearRandomWriteTargets.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Graphics.ClearRandomWriteTargets.html"
source_sha256: 3244f534c64b465d331a6519d412aec1fc5d5d82b7d5c329b8e8a9ba5aeb9b6e
---

# [Graphics](Graphics.md).ClearRandomWriteTargets

## Declaration

```csharp
public static void ClearRandomWriteTargets();
```

### Description

Unset random write targets for [Shader Model 4.5](../Manual/SL-ShaderCompileTargets.md) level pixel shaders.

This function unsets any "random write" targets that were previously set with [SetRandomWriteTarget](Graphics.SetRandomWriteTarget.md).
