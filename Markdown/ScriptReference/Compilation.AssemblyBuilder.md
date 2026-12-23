---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Compilation.AssemblyBuilder.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Compilation.AssemblyBuilder.html"
source_sha256: 8c475e6fbe1af7836f4345a2a5cb505a3e623d5fc2255209319ed78223670205
---

**Method group is Obsolete**

# AssemblyBuilder

class in
UnityEditor.Compilation

## Declaration

```csharp
Obsolete
```

### Description

Compiles scripts outside the Assets folder into a managed assembly that can be used inside the Assets folder.

The AssemblyBuilder class compiles scripts that are outside the Assets folder into a managed assembly, with the same references and #define directives as scripts inside the Assets folder. This is useful for building assemblies of scripts you do not want placed in the Assets folder.  
  
See AssemblyBuilder.Build for an example of how to use this class.
