---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Experimental.Rendering.ScriptableBakedReflectionSystemSettings-system.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Experimental.Rendering.ScriptableBakedReflectionSystemSettings-system.html"
source_sha256: 7f0e41b73ea166ceac55688378f2de4b6d60f3a83b9712b15284c02c72d7d4a0
---

**Experimental**: this API is experimental and might be changed or removed in the future.

# [ScriptableBakedReflectionSystemSettings](Experimental.Rendering.ScriptableBakedReflectionSystemSettings.md).system

## Declaration

```csharp
public static Experimental.Rendering.IScriptableBakedReflectionSystem system;
```

### Description

The currently active ScriptableBakedReflectionSystem, see [IScriptableBakedReflectionSystem](Experimental.Rendering.IScriptableBakedReflectionSystem.md).

Set this property in a class with [InitializeOnLoadAttribute](InitializeOnLoadAttribute.md) or a method with [InitializeOnLoadMethodAttribute](InitializeOnLoadMethodAttribute.md) with your own implementation.

```csharp
using UnityEditor;
using UnityEditor.Experimental.Rendering;

// Empty ScriptableBakedReflectionSystem for the exemple
class CustomScriptableBakedReflectionSystem : ScriptableBakedReflectionSystem
{
    public CustomScriptableBakedReflectionSystem()
        : base(1)
    {
    }
}

class CustomScriptableBakedReflectionSystemIntegration
{
    [InitializeOnLoadMethod]
    static void Initialize()
    {
        ScriptableBakedReflectionSystemSettings.system = new CustomScriptableBakedReflectionSystem();
    }
}
```
