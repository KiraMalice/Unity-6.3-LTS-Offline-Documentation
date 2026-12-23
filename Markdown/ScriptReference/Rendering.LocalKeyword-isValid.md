---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.LocalKeyword-isValid.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.LocalKeyword-isValid.html"
source_sha256: de081b588b053da836e03286746a76846958617a548adcbf74894eb8f8eba1ce
---

# [LocalKeyword](Rendering.LocalKeyword.md).isValid

## Declaration

```csharp
public bool isValid;
```

### Description

Specifies whether this local shader keyword is valid (Read Only).

A local shader keyword is invalid if:

- It doesn't exist in the [local keyword space](Rendering.LocalKeywordSpace.md) of the shader or compute shader you pass into the constructor.
- If Unity can't find it when you call [LocalKeywordSpace.FindKeyword](Rendering.LocalKeywordSpace.FindKeyword.md).

If you use an invalid local shader keyword as an argument for [Material.EnableKeyword](Material.EnableKeyword.md), [Material.DisableKeyword](Material.DisableKeyword.md), [ComputeShader.EnableKeyword](ComputeShader.EnableKeyword.md), or [ComputeShader.DisableKeyword](ComputeShader.DisableKeyword.md), it has no effect. If you use an invalid local shader keyword as an argument for [Material.IsKeywordEnabled](Material.IsKeywordEnabled.md) or [ComputeShader.IsKeywordEnabled](ComputeShader.IsKeywordEnabled.md), these functions return `false`.  
  
Additional resources: [LocalKeywordSpace](Rendering.LocalKeywordSpace.md), [Material.EnableKeyword](Material.EnableKeyword.md), [Material.DisableKeyword](Material.DisableKeyword.md), [ComputeShader.EnableKeyword](ComputeShader.EnableKeyword.md), [ComputeShader.DisableKeyword](ComputeShader.DisableKeyword.md), [Material.IsKeywordEnabled]], [ComputeShader.IsKeywordEnabled](ComputeShader.IsKeywordEnabled.md).
