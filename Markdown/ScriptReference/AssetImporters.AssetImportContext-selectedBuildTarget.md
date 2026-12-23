---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AssetImporters.AssetImportContext-selectedBuildTarget.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AssetImporters.AssetImportContext-selectedBuildTarget.html"
source_sha256: 32efeb591a8b926c8ec7dfa31afbe71a837590a6802c8e3c8dad7f46623852d6
---

# [AssetImportContext](AssetImporters.AssetImportContext.md).selectedBuildTarget

## Declaration

```csharp
public BuildTarget selectedBuildTarget;
```

### Description

Returns the current build target and creates a dependency on the target platform within a scripted importer.

This property returns the current build target platform (similar to EditorUserBuildSettings.activeBuildTarget), however this property is provided specifically as a way for you to create a dependency on the build target within a scripted importer.  
  
You should use this property if you are writing a scripted importer and you want your importer to generate different results based on the target platform.
Using this property within a scripted importer creates a platform dependency in your importer. This means when you change the Editor's active build target, all assets imported by this importer will be automatically re-imported to reflect any changes caused by the dependency you set up.  
  
*Note: If you are not writing an importer, and just want to read the currently selected build target, you should use* [EditorUserBuildSettings.activeBuildTarget](EditorUserBuildSettings-activeBuildTarget.md).
