---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LOD.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LOD.html"
source_sha256: de2ed2f57bf3b2dcdf59d8422123877d59f80a8e525366c2c7f32824072875d7
---

# LOD

struct in
UnityEngine

/

Implemented in:[UnityEngine.CoreModule](UnityEngine.CoreModule.md)

## Declaration

```csharp

```

### Description

A structure that you can pass to [LODGroup.SetLODs](LODGroup.SetLODs.md) to configure a particular LOD level on a LODGroup.

### Properties

| Property | Description |
| --- | --- |
| [fadeTransitionWidth](LOD-fadeTransitionWidth.md) | Width of the cross-fade transition zone (proportion to the current LOD's whole length) [0-1]. Only used if it's not animated. |
| [renderers](LOD-renderers.md) | List of renderers for this LOD level. |
| [screenRelativeTransitionHeight](LOD-screenRelativeTransitionHeight.md) | The screen relative height to use for the transition [0-1]. |

### Constructors

| Constructor | Description |
| --- | --- |
| [LOD](LOD-ctor.md) | Construct a LOD. |
