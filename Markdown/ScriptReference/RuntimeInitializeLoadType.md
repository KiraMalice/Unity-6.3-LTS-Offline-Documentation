---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/RuntimeInitializeLoadType.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/RuntimeInitializeLoadType.html"
source_sha256: 906ab21aefbdb3717816fa671cb1a7d2c74d89c8f69146d7c1f67d21c7877dfa
---

# RuntimeInitializeLoadType

enumeration

## Declaration

```csharp

```

### Description

Specifies when to get a callback during the startup of the runtime or when entering play mode in the Editor. Used with [RuntimeInitializeOnLoadMethodAttribute](RuntimeInitializeOnLoadMethodAttribute.md).

See the [RuntimeInitializeOnLoadMethodAttribute](RuntimeInitializeOnLoadMethodAttribute.md) documentation for the execution order between the various options.

### Properties

| Property | Description |
| --- | --- |
| [AfterSceneLoad](RuntimeInitializeLoadType.AfterSceneLoad.md) | Callback invoked when the first scene's objects are loaded into memory and after Awake has been called. |
| [BeforeSceneLoad](RuntimeInitializeLoadType.BeforeSceneLoad.md) | Callback invoked when the first scene's objects are loaded into memory but before Awake has been called. |
| [AfterAssembliesLoaded](RuntimeInitializeLoadType.AfterAssembliesLoaded.md) | Callback invoked when all assemblies are loaded and preloaded assets are initialized. At this time the objects of the first scene have not been loaded yet. |
| [BeforeSplashScreen](RuntimeInitializeLoadType.BeforeSplashScreen.md) | Callback invoked before the splash screen is shown. At this time the objects of the first scene have not been loaded yet. |
| [SubsystemRegistration](RuntimeInitializeLoadType.SubsystemRegistration.md) | Callback invoked when starting up the runtime. Called before the first scene is loaded. |
