---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Sysroot.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Sysroot.html"
source_sha256: 75b5ac1b60f976254778050be96e5237ea9b759f4591feca2a69b4f3f3f8a5e2
---

# Sysroot

class in
UnityEditor

## Declaration

```csharp

```

### Description

Base class for implementing sysroots and toolchains for IL2CPP

### Properties

| Property | Description |
| --- | --- |
| [HostArch](Sysroot.HostArch.md) | Returns name of the host architecture |
| [HostPlatform](Sysroot.HostPlatform.md) | Returns name of the host platform |
| [Name](Sysroot.Name.md) | Returns name of the sysroot |
| [TargetArch](Sysroot.TargetArch.md) | Returns name of the target architecture |
| [TargetPlatform](Sysroot.TargetPlatform.md) | Returns name of the target platform |

### Public Methods

| Method | Description |
| --- | --- |
| [GetIl2CppAdditionalDefines](Sysroot.GetIl2CppAdditionalDefines.md) | Returns an array of additional defines. |
| [GetIl2CppAdditionalIncludeDirectories](Sysroot.GetIl2CppAdditionalIncludeDirectories.md) | Returns an array of additional include directories. |
| [GetIl2CppAdditionalLibraries](Sysroot.GetIl2CppAdditionalLibraries.md) | Returns an array of additional static libraries. |
| [GetIl2CppAdditionalLinkDirectories](Sysroot.GetIl2CppAdditionalLinkDirectories.md) | Returns an array of additional link directories. |
| [GetIl2CppArguments](Sysroot.GetIl2CppArguments.md) | Returns the next Il2Cpp argument on each call |
| [GetIl2CppCompilerFlags](Sysroot.GetIl2CppCompilerFlags.md) | Returns compiler flags string to pass to Il2Cpp |
| [GetIl2CppLinkerFlags](Sysroot.GetIl2CppLinkerFlags.md) | Returns linker flags string to pass to Il2Cpp |
| [GetIl2CppLinkerFlagsFile](Sysroot.GetIl2CppLinkerFlagsFile.md) | Returns linker flags file string to pass to Il2Cpp. |
| [GetSysrootPath](Sysroot.GetSysrootPath.md) | Returns path to sysroot |
| [GetToolchainPath](Sysroot.GetToolchainPath.md) | Returns path to toolchain |
| [Initialize](Sysroot.Initialize.md) | Initializes sysroot |
