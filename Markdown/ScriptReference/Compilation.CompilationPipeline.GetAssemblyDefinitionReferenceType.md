---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Compilation.CompilationPipeline.GetAssemblyDefinitionReferenceType.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Compilation.CompilationPipeline.GetAssemblyDefinitionReferenceType.html"
source_sha256: f50a4c0b781b866a70e2129e11a5d88ac2fe88780eaa5d8629d00551bf7703dd
---

# [CompilationPipeline](Compilation.CompilationPipeline.md).GetAssemblyDefinitionReferenceType

## Declaration

```csharp
public static Compilation.AssemblyDefinitionReferenceType GetAssemblyDefinitionReferenceType(string reference);
```

### Parameters

| Parameter | Description |
| --- | --- |
| reference | The given assembly definition file reference. |

### Returns

**AssemblyDefinitionReferenceType**
Whether the reference is a GUID or assembly name.

### Description

Utility method to determine whether an Assembly Definition File reference is a GUID reference or an assembly name reference.
