---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Experimental.GlobalIllumination.Lightmapping.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Experimental.GlobalIllumination.Lightmapping.html"
source_sha256: ba6894065d6576d46ad3a36c67f9c77f071dd70f32768c342b930b147934f142
---

**Experimental**: this API is experimental and might be changed or removed in the future.

# Lightmapping

class in
UnityEngine.Experimental.GlobalIllumination

/

Implemented in:[UnityEngine.CoreModule](UnityEngine.CoreModule.md)

## Declaration

```csharp

```

### Description

Interface to the light baking backends.

### Static Methods

| Method | Description |
| --- | --- |
| [GetDelegate](Experimental.GlobalIllumination.Lightmapping.GetDelegate.md) | Get the currently set conversion delegate. |
| [ResetDelegate](Experimental.GlobalIllumination.Lightmapping.ResetDelegate.md) | Resets the light conversion delegate to Unity's default conversion function. |
| [SetDelegate](Experimental.GlobalIllumination.Lightmapping.SetDelegate.md) | The delegate for converting a list of lights into LightDataGI structures for light baking backends. |

### Delegates

| Delegate | Description |
| --- | --- |
| [RequestLightsDelegate](Experimental.GlobalIllumination.Lightmapping.RequestLightsDelegate.md) | Delegate called when converting lights into a form that the baking backends understand. |
