---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Compilation.CompilationPipeline.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Compilation.CompilationPipeline.html"
source_sha256: a2bc66f1163b377580df9d413a0571521e9df35f16f2c44279915dc1c4831904
---

# CompilationPipeline

class in
UnityEditor.Compilation

## Declaration

```csharp

```

### Description

Methods and properties for script compilation pipeline.

### Static Properties

| Property | Description |
| --- | --- |
| [codeOptimization](Compilation.CompilationPipeline-codeOptimization.md) | Current code optimization mode. |

### Static Methods

| Method | Description |
| --- | --- |
| [AssemblyDefinitionReferenceGUIDToGUID](Compilation.CompilationPipeline.AssemblyDefinitionReferenceGUIDToGUID.md) | Converts an assembly definition file GUID reference to a GUID string. |
| [GetAssemblies](Compilation.CompilationPipeline.GetAssemblies.md) | Get all script assemblies compiled by Unity filtered by AssembliesType. |
| [GetAssemblyDefinitionFilePathFromAssemblyName](Compilation.CompilationPipeline.GetAssemblyDefinitionFilePathFromAssemblyName.md) | Returns the assembly definition file path from an assembly name. Returns null if there is no assembly definition file for the given assembly name. |
| [GetAssemblyDefinitionFilePathFromAssemblyReference](Compilation.CompilationPipeline.GetAssemblyDefinitionFilePathFromAssemblyReference.md) | Returns the assembly definition file path for an Assembly Definition File GUID or assembly name reference. Returns null if there is no assembly definition file for the given assembly reference. |
| [GetAssemblyDefinitionFilePathFromScriptPath](Compilation.CompilationPipeline.GetAssemblyDefinitionFilePathFromScriptPath.md) | Returns the assembly definition file path for a source (script) path. Returns null if there is no assembly definition file for the given script path. |
| [GetAssemblyDefinitionPlatforms](Compilation.CompilationPipeline.GetAssemblyDefinitionPlatforms.md) | Returns all the platforms supported by assembly definition files.Additional resources: AssemblyDefinitionPlatform. |
| [GetAssemblyDefinitionReferenceType](Compilation.CompilationPipeline.GetAssemblyDefinitionReferenceType.md) | Utility method to determine whether an Assembly Definition File reference is a GUID reference or an assembly name reference. |
| [GetAssemblyNameFromScriptPath](Compilation.CompilationPipeline.GetAssemblyNameFromScriptPath.md) | Returns the assembly name for a source (script) path. Returns null if there is no assembly name for the given script path. |
| [GetAssemblyRootNamespaceFromScriptPath](Compilation.CompilationPipeline.GetAssemblyRootNamespaceFromScriptPath.md) | Gets the root namespace associated with the given script path. |
| [GetDefinesFromAssemblyName](Compilation.CompilationPipeline.GetDefinesFromAssemblyName.md) | Lists all the #define directives used to compile the specified assembly. |
| [GetPrecompiledAssemblyNames](Compilation.CompilationPipeline.GetPrecompiledAssemblyNames.md) | Get all precompiled assembly names. |
| [GetPrecompiledAssemblyPathFromAssemblyName](Compilation.CompilationPipeline.GetPrecompiledAssemblyPathFromAssemblyName.md) | Returns the Assembly file path from an assembly name. Returns null if there is no Precompiled Assembly name match. |
| [GetPrecompiledAssemblyPaths](Compilation.CompilationPipeline.GetPrecompiledAssemblyPaths.md) | Returns the paths to the precompiled assemblies which are included when building editor assemblies and match any of the given PrecompiledAssemblySources. |
| [GetResponseFileDefinesFromAssemblyName](Compilation.CompilationPipeline.GetResponseFileDefinesFromAssemblyName.md) | Lists all the #define directives used to compile the specified assembly, that is from a Response File. |
| [GetSystemAssemblyDirectories](Compilation.CompilationPipeline.GetSystemAssemblyDirectories.md) | Use this to get a list of directories containing system references for the specific ApiCompatibilityLevel. |
| [GUIDToAssemblyDefinitionReferenceGUID](Compilation.CompilationPipeline.GUIDToAssemblyDefinitionReferenceGUID.md) | Converts the given GUID to an assembly definition file GUID reference. |
| [IsDefineConstraintsCompatible](Compilation.CompilationPipeline.IsDefineConstraintsCompatible.md) | Allows you to test whether the specified #define constraints are satisfied by the specified list of #define directives. |
| [ParseResponseFile](Compilation.CompilationPipeline.ParseResponseFile.md) | Retrieves the ResponseFileData describing the content of the response file. |
| [RequestScriptCompilation](Compilation.CompilationPipeline.RequestScriptCompilation.md) | Allows you to request that the Editor recompile scripts in the project. |

### Events

| Event | Description |
| --- | --- |
| [assemblyCompilationFinished](Compilation.CompilationPipeline-assemblyCompilationFinished.md) | An event that is invoked on the main thread when compilation of an assembly finishes. |
| [assemblyCompilationNotRequired](Compilation.CompilationPipeline-assemblyCompilationNotRequired.md) | An event that is invoked on the main thread when an assembly does not require compilation. |
| [assemblyCompilationStarted](Compilation.CompilationPipeline-assemblyCompilationStarted.md) | An event that is invoked on the main thread when the assembly build starts. |
| [codeOptimizationChanged](Compilation.CompilationPipeline-codeOptimizationChanged.md) | This event triggers whenever the codeOptimization property changes between Debug and Release modes. |
| [compilationFinished](Compilation.CompilationPipeline-compilationFinished.md) | An event that is invoked on the main thread when the compilation of assemblies finishes. |
| [compilationStarted](Compilation.CompilationPipeline-compilationStarted.md) | An event that is invoked on the main thread when the compilation of assemblies starts. |
