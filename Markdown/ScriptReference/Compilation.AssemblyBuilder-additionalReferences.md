---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Compilation.AssemblyBuilder-additionalReferences.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Compilation.AssemblyBuilder-additionalReferences.html"
source_sha256: a0ca759f1af5aa3e04d37ab58ac82f51bc80e29b3e8b5cb4cb4acbceafe983e1
---

**Method group is Obsolete**

# [AssemblyBuilder](Compilation.AssemblyBuilder.md).additionalReferences

## Declaration

```csharp
Obsolete 

public string[] additionalReferences;
```

### Description

Additional assembly references passed to compilation of the assembly.

By default the same references that are added to scripts inside the Assets folder are added the assembly build. This property allows to add additional references. References paths are relative to project root and must include full filename with .dll extension.  
  
The default references are in part controlled by AssemblyBuilder.flags, AssemblyBuilder.buildTarget and AssemblyBuilder.buildTargetGroup.  
  
Additional resources: AssemblyBuilder.defaultReferences.
