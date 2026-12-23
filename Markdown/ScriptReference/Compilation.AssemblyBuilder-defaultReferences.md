---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Compilation.AssemblyBuilder-defaultReferences.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Compilation.AssemblyBuilder-defaultReferences.html"
source_sha256: 7bec059b06757dff13e66be8937fd2b4358772cf82a75ea6cd75e34da1f62136
---

**Method group is Obsolete**

# [AssemblyBuilder](Compilation.AssemblyBuilder.md).defaultReferences

## Declaration

```csharp
Obsolete 

public string[] defaultReferences;
```

### Description

Default references used when compiling the assembly.

The same default references that are added to scripts inside the Assets folder are added the assembly build. This property returns the default references.  
  
The default references are in part controlled by AssemblyBuilder.flags, AssemblyBuilder.buildTarget and AssemblyBuilder.buildTargetGroup.
