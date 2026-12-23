---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/PlayerSettings-useReferenceAssemblies.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/PlayerSettings-useReferenceAssemblies.html"
source_sha256: f9664d7ddbfbf110fa33e192639c254f62cbaab6672cd0a55411715bff1c1bcf
---

**Method group is Obsolete**

# [PlayerSettings](PlayerSettings.md).useReferenceAssemblies

[Switch to Manual](../Manual/class-PlayerSettings.md "Go to PlayerSettings Component in the Manual")

## Declaration

```csharp
Obsolete 

public static bool useReferenceAssemblies;
```

### Description

Set to true to make Unity use Roslyn reference assemblies when compiling scripts. Enabled by default.

By default, Unity uses Roslyn reference assemblies to compile scripts in the Editor. This allows Unity to skip compilation of referenced assemblies if their metadata has not changed since the last compilation. As a result, compilation and iteration times are faster when developing in the Editor. If you disable this setting, when a script is modified, Unity recompiles all referenced assemblies regardless of whether the assembly metadata has changed.  
  
You should only disable this property if you are having issues or crashes with script compilation in the Editor
