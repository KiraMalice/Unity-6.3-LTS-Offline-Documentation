---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/RuntimeInitializeOnLoadMethodAttribute.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/RuntimeInitializeOnLoadMethodAttribute.html"
source_sha256: 72127903ff626b9f6147e15d12ba3407553f09cfe2b0d74d6ba793a34901d3e4
---

# RuntimeInitializeOnLoadMethodAttribute

class in
UnityEngine

/

Inherits from:[Scripting.PreserveAttribute](Scripting.PreserveAttribute.md)

/

Implemented in:[UnityEngine.CoreModule](UnityEngine.CoreModule.md)

## Declaration

```csharp

```

### Description

Use this attribute to get a callback when the runtime is starting up and loading the first scene.

Use the various options for [RuntimeInitializeLoadType](RuntimeInitializeLoadType.md) to control when the method is invoked in the startup sequence.   
  
The following list shows the execution order of the [RuntimeInitializeLoadType](RuntimeInitializeLoadType.md) callbacks:

1. Various low level systems are initialized (window, assemblies, gfx etc.)
2. [RuntimeInitializeLoadType.SubsystemRegistration](RuntimeInitializeLoadType.SubsystemRegistration.md) and [RuntimeInitializeLoadType.AfterAssembliesLoaded](RuntimeInitializeLoadType.AfterAssembliesLoaded.md) callbacks are invoked.
3. More setup (input systems etc.)
4. [RuntimeInitializeLoadType.BeforeSplashScreen](RuntimeInitializeLoadType.BeforeSplashScreen.md) callback is invoked.
5. First scene starts loading.
6. [RuntimeInitializeLoadType.BeforeSceneLoad](RuntimeInitializeLoadType.BeforeSceneLoad.md) callback is invoked. Objects of the scene are loaded but `Awake` hasn't been called yet. All objects are considered inactive.
7. `Awake` and `OnEnable` are invoked on MonoBehaviours.
8. [RuntimeInitializeLoadType.AfterSceneLoad](RuntimeInitializeLoadType.AfterSceneLoad.md) callback is invoked. Objects of the scene are considered fully loaded and setup. Active objects can be found with FindObjectsByType.

The above details are when starting up a Player build. When entering Play mode in the Editor the same invocations are ensured.  
  
The default callback invocation time is [RuntimeInitializeLoadType.AfterSceneLoad](RuntimeInitializeLoadType.AfterSceneLoad.md).
The execution order within each of the [RuntimeInitializeLoadType](RuntimeInitializeLoadType.md) callbacks is not guaranteed.  
  
**Note:** Use the [AlwaysLinkAssemblyAttribute](Scripting.AlwaysLinkAssemblyAttribute.md) on package or precompiled assemblies that contain one or more methods with the `[RuntimeInitializeOnLoadMethod]` attribute, but which may not contain types used directly or indirectly in any scenes built for the project.  
  
Additional resources: [Managed code stripping](../Manual/managed-code-stripping.md)

```csharp
// Demonstration of the RuntimeInitializeOnLoadMethod attribute
using UnityEngine;

class MyClass
{
    [RuntimeInitializeOnLoadMethod(RuntimeInitializeLoadType.BeforeSplashScreen)]
    static void OnBeforeSplashScreen()
    {
        Debug.Log("Before SplashScreen is shown and before the first scene is loaded.");
    }

    [RuntimeInitializeOnLoadMethod(RuntimeInitializeLoadType.BeforeSceneLoad)]
    static void OnBeforeSceneLoad()
    {
        Debug.Log("First scene loading: Before Awake is called.");
    }

    [RuntimeInitializeOnLoadMethod(RuntimeInitializeLoadType.AfterSceneLoad)]
    static void OnAfterSceneLoad()
    {
        Debug.Log("First scene loaded: After Awake is called.");
    }

    [RuntimeInitializeOnLoadMethod]
    static void OnRuntimeInitialized()
    {
        Debug.Log("Runtime initialized: First scene loaded: After Awake is called.");
    }
}
```

### Properties

| Property | Description |
| --- | --- |
| [loadType](RuntimeInitializeOnLoadMethodAttribute-loadType.md) | Controling the callback invocation time. |

### Constructors

| Constructor | Description |
| --- | --- |
| [RuntimeInitializeOnLoadMethodAttribute](RuntimeInitializeOnLoadMethodAttribute-ctor.md) | Use the RuntimeInitializeLoadType to control when the callback is invoked. |

### Inherited Members
