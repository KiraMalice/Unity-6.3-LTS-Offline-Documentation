---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ImageEffectAfterScale.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ImageEffectAfterScale.html"
source_sha256: 1a76f252a43cb8b4d6032d793d65f046292dcaf73e0f642a4f3f7eaafd5129e9
---

# ImageEffectAfterScale

class in
UnityEngine

/

Implemented in:[UnityEngine.CoreModule](UnityEngine.CoreModule.md)

## Declaration

```csharp

```

### Description

Any Image Effect with this attribute will be rendered after Dynamic Resolution stage.

If you wish your image effect to be applied after the Dynamic Resolution has scaled back up add this attribute. The effect will be rendered at full resolution, important for effects that are in some way dependant on the screen width and height being a certain size.
