---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Experimental.GlobalIllumination.Cookie.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Experimental.GlobalIllumination.Cookie.html"
source_sha256: b15c2ae94194901b22e68a8a98e146d586c5069847e8e7af31b15a41b500c548
---

**Experimental**: this API is experimental and might be changed or removed in the future.

# Cookie

struct in
UnityEngine.Experimental.GlobalIllumination

/

Implemented in:[UnityEngine.CoreModule](UnityEngine.CoreModule.md)

## Declaration

```csharp

```

### Description

A helper structure used to initialize a LightDataGI structure with cookie information.

### Properties

| Property | Description |
| --- | --- |
| [entityId](Experimental.GlobalIllumination.Cookie-entityId.md) | The cookie texture's entityId projected by the light. |
| [scale](Experimental.GlobalIllumination.Cookie-scale.md) | The uniform scale factor for downscaling cookies during lightmapping. Can be used as an optimization when full resolution cookies are not needed for indirect lighting. |
| [sizes](Experimental.GlobalIllumination.Cookie-sizes.md) | The scale factors controlling how the directional light's cookie is projected into the scene. This parameter should be set to 1 for all other light types. |

### Static Methods

| Method | Description |
| --- | --- |
| [Defaults](Experimental.GlobalIllumination.Cookie.Defaults.md) | Returns a default initialized cookie helper struct. |
