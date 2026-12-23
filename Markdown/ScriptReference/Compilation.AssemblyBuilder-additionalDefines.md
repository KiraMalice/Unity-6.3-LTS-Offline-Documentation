---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Compilation.AssemblyBuilder-additionalDefines.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Compilation.AssemblyBuilder-additionalDefines.html"
source_sha256: 55eb04bbb673e7989f1fac43ab097fee78bec72dadf74a000445c0c7f6629054
---

**Method group is Obsolete**

# [AssemblyBuilder](Compilation.AssemblyBuilder.md).additionalDefines

## Declaration

```csharp
Obsolete 

public string[] additionalDefines;
```

### Description

Additional #define directives passed to compilation of the assembly.

By default the same #define directives that are added to scripts inside the Assets folder are added the assembly build. This property allows to add additional #define directives.  
  
The default #define directives are in part controlled by AssemblyBuilder.flags, AssemblyBuilder.buildTarget and AssemblyBuilder.buildTargetGroup.  
  
Additional resources: AssemblyBuilder.defaultDefines.
