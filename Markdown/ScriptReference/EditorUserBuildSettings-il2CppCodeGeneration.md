---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/EditorUserBuildSettings-il2CppCodeGeneration.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/EditorUserBuildSettings-il2CppCodeGeneration.html"
source_sha256: 7edd7cbf9edfb2268021d909d0c0e6384c992854c1ad5437d2c3fb4a7fca3d5a
---

**Removed**

# [EditorUserBuildSettings](EditorUserBuildSettings.md).il2CppCodeGeneration

## Declaration

```csharp
Obsolete 

public static Build.Il2CppCodeGeneration il2CppCodeGeneration;
```

### Description

Specifies code generation option for IL2CPP.

There are two options for IL2CPP code generation. [Il2CppCodeGeneration.OptimizeSpeed](Build.Il2CppCodeGeneration.OptimizeSpeed.md) generates code that is optimized for runtime performance. This is the default and the behavior in previous versions of Unity. [Il2CppCodeGeneration.OptimizeSize](Build.Il2CppCodeGeneration.OptimizeSize.md) generates code that is optimized for build size and iteration. It generates less code and produces a smaller build but may have an impact on runtime performance, especially for generic code. You should consider this option when faster build times are important, such as when iterating on changes.  
  
Additionally, [Il2CppCodeGeneration.OptimizeSize](Build.Il2CppCodeGeneration.OptimizeSize.md) generates a universal version of each generic type and method. This avoids some restrictions [Il2CppCodeGeneration.OptimizeSpeed](Build.Il2CppCodeGeneration.OptimizeSpeed.md) has when executing generic code.
