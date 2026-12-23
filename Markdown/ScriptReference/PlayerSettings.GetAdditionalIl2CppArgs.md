---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/PlayerSettings.GetAdditionalIl2CppArgs.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/PlayerSettings.GetAdditionalIl2CppArgs.html"
source_sha256: c36bc9f11d11eccb2c924a83a22f273842ce683ef54dfdc9110486d8b214a748
---

# [PlayerSettings](PlayerSettings.md).GetAdditionalIl2CppArgs

[Switch to Manual](../Manual/class-PlayerSettings.md "Go to PlayerSettings Component in the Manual")

## Declaration

```csharp
public static string GetAdditionalIl2CppArgs();
```

### Returns

**string**
Additional arguments passed to the IL2CPP compiler during the build process.

### Description

Obtain the additional arguments passed to the IL2CPP compiler during the player build process.

Returns a string of the additional arguments set for an IL2CPP build. The Unity editor normally passes a number of command line arguments to IL2CPP as part of the build process. This method returns any additional arguments that have been provided via the SetAdditionalIl2CppArgs method.  
  
This method is only useful for advanced uses cases. For most projects, there is no need to add provide to IL2CPP with additional arguments.
