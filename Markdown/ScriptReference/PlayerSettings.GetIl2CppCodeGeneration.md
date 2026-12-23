---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/PlayerSettings.GetIl2CppCodeGeneration.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/PlayerSettings.GetIl2CppCodeGeneration.html"
source_sha256: b0eef6cc6981e6fe58051402ef11a91091cc3aaba9647d42e997ec2dc8087a0d
---

# [PlayerSettings](PlayerSettings.md).GetIl2CppCodeGeneration

[Switch to Manual](../Manual/class-PlayerSettings.md "Go to PlayerSettings Component in the Manual")

## Declaration

```csharp
public static Build.Il2CppCodeGeneration GetIl2CppCodeGeneration(Build.NamedBuildTarget buildTarget);
```

### Parameters

| Parameter | Description |
| --- | --- |
| buildTarget | The [NamedBuildTarget](Build.NamedBuildTarget.md). |

### Returns

**Il2CppCodeGeneration**
Returns code generation option for the specified build target.

### Description

Gets the value of code generation option for IL2CPP.
