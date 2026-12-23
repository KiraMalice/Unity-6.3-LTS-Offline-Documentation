---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ShaderUtil-anythingCompiling.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ShaderUtil-anythingCompiling.html"
source_sha256: bbee4d3241013bc26cf48b172477b61e4ed86a67dbcda255b2f6d3637aa53d25
---

# [ShaderUtil](ShaderUtil.md).anythingCompiling

## Declaration

```csharp
public static bool anythingCompiling;
```

### Description

When true, the Editor is compiling some Shaders asynchronously at the point of query.

You can use this property to detect if the Editor is compiling Shaders asynchronously. This enables you to refresh custom tools and Views after compilation has finished.  
  
Additional resources: [allowAsyncCompilation](ShaderUtil-allowAsyncCompilation.md), [SetAsyncCompilation](ShaderUtil.SetAsyncCompilation.md), [RestoreAsyncCompilation](ShaderUtil.RestoreAsyncCompilation.md), [IsPassCompiled](ShaderUtil.IsPassCompiled.md), [CompilePass](ShaderUtil.CompilePass.md).
