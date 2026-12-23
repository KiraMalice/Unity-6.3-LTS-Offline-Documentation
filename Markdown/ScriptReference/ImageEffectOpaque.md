---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ImageEffectOpaque.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ImageEffectOpaque.html"
source_sha256: 98c82547488252d368c240e75bfb8e6805278b82eb867fdb23738335045877a3
---

# ImageEffectOpaque

class in
UnityEngine

/

Implemented in:[UnityEngine.CoreModule](UnityEngine.CoreModule.md)

## Declaration

```csharp

```

### Description

Any Image Effect with this attribute will be rendered after opaque geometry but before transparent geometry.

This allows for effects which extensively use the depth buffer (SSAO, etc) to affect only opaque pixels. This attribute can be used to reduce the amount of visual artifacts in a Scene with post processing.
