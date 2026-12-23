---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/BuildOptions.PatchPackage.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/BuildOptions.PatchPackage.html"
source_sha256: 2bf80ce0b75753e467301f4f36f086b2d7e321617079840be3ec5feedf8b5275
---

# [BuildOptions](BuildOptions.md).PatchPackage

## Declaration

```csharp

```

### Description

Patch a [Development](BuildOptions.Development.md) app package rather than completely rebuilding it.  
  
Supported only on Android platform.

Use the `PatchPackage` option in your build script to rebuild and deploy project changes. Patching an existing deployment can be significantly faster than rebuilding the entire application. Only [Development](BuildOptions.Development.md) builds can be patched.  
  
To patch a package, build the project using the following options in your build script: `BuildOptions.PatchPackage` or [BuildOptions.Development](BuildOptions.Development.md). Alternatively, you can click the **Patch** or **Patch And Run** buttons on the **Build Settings** window.  
  
This option will implicitly change some options to enhance performance of deployment. The application will not be split using expansion files (such as OBB).
