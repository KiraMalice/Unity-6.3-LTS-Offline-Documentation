---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/PlayerSettings.SetIl2CppCodeGeneration.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/PlayerSettings.SetIl2CppCodeGeneration.html"
source_sha256: 617985e243be9429ca192e219a159b6b8f8672b8daa65449cb55d1ea21294c6f
---

# [PlayerSettings](PlayerSettings.md).SetIl2CppCodeGeneration

[Switch to Manual](../Manual/class-PlayerSettings.md "Go to PlayerSettings Component in the Manual")

## Declaration

```csharp
public static void SetIl2CppCodeGeneration(Build.NamedBuildTarget buildTarget,
Build.Il2CppCodeGeneration value);
```

### Parameters

| Parameter | Description |
| --- | --- |
| buildTarget | The [NamedBuildTarget](Build.NamedBuildTarget.md). |
| value | Code generation option. |

### Description

Sets the code generation option for IL2CPP for the specified build target.

There are two options for IL2CPP code generation. [Il2CppCodeGeneration.OptimizeSpeed](Build.Il2CppCodeGeneration.OptimizeSpeed.md) generates code that is optimized for runtime performance. This is the default and the behavior in previous versions of Unity. [Il2CppCodeGeneration.OptimizeSize](Build.Il2CppCodeGeneration.OptimizeSize.md) generates code that is optimized for build size and iteration. It generates less code and produces a smaller build but may have an impact on runtime performance, especially for generic code. You should consider this option when faster build times are important, such as when iterating on changes.  
  
Additionally, [Il2CppCodeGeneration.OptimizeSize](Build.Il2CppCodeGeneration.OptimizeSize.md) generates a universal version of each generic type and method. This avoids some restrictions [Il2CppCodeGeneration.OptimizeSpeed](Build.Il2CppCodeGeneration.OptimizeSpeed.md) has when executing generic code.
