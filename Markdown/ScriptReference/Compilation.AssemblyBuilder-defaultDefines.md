---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Compilation.AssemblyBuilder-defaultDefines.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Compilation.AssemblyBuilder-defaultDefines.html"
source_sha256: 666a87393535035c9090764aab4586861eb798860c27c2a0e5935a890202410b
---

**Method group is Obsolete**

# [AssemblyBuilder](Compilation.AssemblyBuilder.md).defaultDefines

## Declaration

```csharp
Obsolete 

public string[] defaultDefines;
```

### Description

Default defines used when compiling the assembly.

The same default #define directives that are added to scripts inside the Assets folder are added the assembly build. This property returns the default defines.  
  
The default #define directives are in part controlled by AssemblyBuilder.flags, AssemblyBuilder.buildTarget and AssemblyBuilder.buildTargetGroup.
