---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Scripting.AlwaysLinkAssemblyAttribute.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Scripting.AlwaysLinkAssemblyAttribute.html"
source_sha256: 24fbcfc07af4f1bf3a81501ea0b3e14e9fab34c97f3c324ec35ebd4f6e541a22
---

# AlwaysLinkAssemblyAttribute

class in
UnityEngine.Scripting

/

Implemented in:[UnityEngine.CoreModule](UnityEngine.CoreModule.md)

## Declaration

```csharp

```

### Description

Ensure an assembly is always processed during managed code stripping.

Use the [assembly: UnityEngine.Scripting.AlwaysLinkAssembly] attribute to force UnityLinker to process the assembly regardless of whether or not the assembly is referenced by another assembly that is included in the build.  
  
Use this attribute on package or precompiled assemblies that contain one or more methods with the `[RuntimeInitializeOnLoadMethod]` attribute, but which may not contain types used directly or indirectly in any scenes built for the project.  
  
Note that this attribute only instructs UnityLinker to process the assembly. If no code elements match the root marking rules for the assembly, UnityLinker still removes the assembly from the build.  
  
The `[AlwaysLinkAssembly]` attribute can only be defined on the assembly. Declare the attribute in any C# file compiled into the assembly, outside the namespace declaration.  
  
Additional resources: [Managed code stripping](../Manual/managed-code-stripping.md)

```csharp
using UnityEngine;
using UnityEngine.Scripting;

[assembly: AlwaysLinkAssembly]

namespace Example
{
    public class Foo
    {
        [RuntimeInitializeOnLoadMethod]
        public void Initialize() {}
    }
}
```
