---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Compilation.Assembly.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Compilation.Assembly.html"
source_sha256: 04827d5c123fddbf134d5a0da7a7e37cabaaffb1913bdb6f0b72c9546ab934c5
---

# Assembly

class in
UnityEditor.Compilation

## Declaration

```csharp

```

### Description

Class that represents an assembly compiled by Unity.

### Properties

| Property | Description |
| --- | --- |
| [allReferences](Compilation.Assembly-allReferences.md) | Returns Assembly.assemblyReferences and Assembly.compiledAssemblyReferences combined.This returns all assemblies that are passed to the compiler when building this assembly,. |
| [assemblyReferences](Compilation.Assembly-assemblyReferences.md) | Assembly references used to build this assembly.The references are also assemblies built as part of the Unity project.Additional resources: Assembly.compiledAssemblyReferences and Assembly.allReferences. |
| [compiledAssemblyReferences](Compilation.Assembly-compiledAssemblyReferences.md) | Assembly references to pre-compiled assemblies that used to build this assembly.Additional resources: Assembly.assemblyReferences and Assembly.allReferences. |
| [compilerOptions](Compilation.Assembly-compilerOptions.md) | Compiler options used to compile the assembly. |
| [defines](Compilation.Assembly-defines.md) | The defines used to compile this assembly. |
| [flags](Compilation.Assembly-flags.md) | Flags for the assembly.Additional resources: AssemblyFlags. |
| [name](Compilation.Assembly-name.md) | The name of the assembly. |
| [outputPath](Compilation.Assembly-outputPath.md) | The full output file path of this assembly. |
| [rootNamespace](Compilation.Assembly-rootNamespace.md) | Sets the root namespace of the assembly. |
| [sourceFiles](Compilation.Assembly-sourceFiles.md) | All the souce files used to compile this assembly. |

### Constructors

| Constructor | Description |
| --- | --- |
| [Assembly](Compilation.Assembly-ctor.md) | Constructor. |
