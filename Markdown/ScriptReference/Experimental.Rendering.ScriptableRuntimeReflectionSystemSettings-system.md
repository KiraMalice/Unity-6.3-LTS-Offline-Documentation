---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Experimental.Rendering.ScriptableRuntimeReflectionSystemSettings-system.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Experimental.Rendering.ScriptableRuntimeReflectionSystemSettings-system.html"
source_sha256: 2efb9404c493698658411014fc862aac23807a9ec97cae64a571642861e5a9a7
---

**Experimental**: this API is experimental and might be changed or removed in the future.

# [ScriptableRuntimeReflectionSystemSettings](Experimental.Rendering.ScriptableRuntimeReflectionSystemSettings.md).system

## Declaration

```csharp
public static Experimental.Rendering.IScriptableRuntimeReflectionSystem system;
```

### Description

The current scriptable runtime reflection system instance.

Set this property in a method with [RuntimeInitializeOnLoadMethodAttribute](RuntimeInitializeOnLoadMethodAttribute.md) with your own implementation.

```csharp
using UnityEngine;
using UnityEngine.Experimental.Rendering;

// Empty ScriptableRuntimeReflectionSystem for the exemple
class CustomScriptableRuntimeReflectionSystem : ScriptableRuntimeReflectionSystem {}

class CustomScriptableRuntimeReflectionSystemIntegration
{
    [RuntimeInitializeOnLoadMethod]
    static void Initialize()
    {
        ScriptableRuntimeReflectionSystemSettings.system = new CustomScriptableRuntimeReflectionSystem();
    }
}
```
