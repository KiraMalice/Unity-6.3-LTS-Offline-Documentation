---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Build.IFilterBuildAssemblies.OnFilterAssemblies.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Build.IFilterBuildAssemblies.OnFilterAssemblies.html"
source_sha256: 917be8fa794dc945d8bc36eced0ccbf945ab4e9c54003260aa20495cc3157d00
---

# [IFilterBuildAssemblies](Build.IFilterBuildAssemblies.md).OnFilterAssemblies

## Declaration

```csharp
public string[] OnFilterAssemblies(BuildOptions buildOptions,
string[] assemblies);
```

### Parameters

| Parameter | Description |
| --- | --- |
| buildOptions | The current build options. |
| assemblies | The list of assemblies that will be included. |

### Returns

**string[]**
Returns the filtered list of assemblies that are included in the build.

### Description

Will be called after building script assemblies, but makes it possible to filter away unwanted scripts to be included.

Each implementation will be called in the order sorted by callbackOrder. The result of each invocation is piped through on the next call to OnFilterAssemblies.
You are not allowed to add new assemblies.  
  
Additional resources: [BuildPlayerProcessor](Build.BuildPlayerProcessor.md), [IPostBuildPlayerScriptDLLs](Build.IPostBuildPlayerScriptDLLs.md), [IUnityLinkerProcessor](Build.IUnityLinkerProcessor.md)

```csharp
using UnityEditor;
using UnityEditor.Build;
using UnityEditor.Build.Reporting;
using UnityEngine;
using System.Linq;

class MyCustomFilter : IFilterBuildAssemblies
{
    public int callbackOrder { get { return 0; } }
    public string[] OnFilterAssemblies(BuildOptions buildOptions, string[] assemblies)
    {
        return assemblies.Where(x => x == "some.dll").ToArray();
    }
}
```
