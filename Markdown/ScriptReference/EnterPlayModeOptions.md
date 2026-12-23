---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/EnterPlayModeOptions.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/EnterPlayModeOptions.html"
source_sha256: b0c85fc341ed1779fdfd1b8ebd0561ffed8ba49db640946f2bb0bfb943441911
---

# EnterPlayModeOptions

enumeration

## Declaration

```csharp

```

### Description

Determines the flags for the Enter Play Mode Options in the Unity Editor.

### Properties

| Property | Description |
| --- | --- |
| [None](EnterPlayModeOptions.None.md) | This makes Unity reload the .NET Application Domain and entire Scene when entering Play Mode. |
| [DisableDomainReload](EnterPlayModeOptions.DisableDomainReload.md) | When Domain Reload is disabled, scripts are not reloaded when entering Play Mode. This makes it quicker to switch to Play Mode, because there's no need to destroy, create and reload the .NET Application Domain. |
| [DisableSceneReload](EnterPlayModeOptions.DisableSceneReload.md) | When Scene Reload is disabled, Unity resets the Scene state and emulates all of the required post-processor calls when entering Play Mode, instead of reloading the whole Scene. This makes it quicker to switch to Play Mode, because there's no need to destroy, create and awaken all the Scene objects, and serialize and deserialize the Scene from disk. |
