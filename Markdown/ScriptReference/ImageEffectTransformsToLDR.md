---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ImageEffectTransformsToLDR.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ImageEffectTransformsToLDR.html"
source_sha256: 3159d0539c680716a34de9cade8115e6143a147a3b11092ab33185d66e9faaf4
---

# ImageEffectTransformsToLDR

class in
UnityEngine

/

Implemented in:[UnityEngine.CoreModule](UnityEngine.CoreModule.md)

## Declaration

```csharp

```

### Description

When using HDR rendering it can sometime be desirable to switch to LDR rendering during ImageEffect rendering.

Using this Attribute on an image effect will cause the destination buffer to be an LDR buffer, and switch the
rest of the Image Effect pipeline into LDR mode. It is the responsibility of the Image Effect that this Attribute
is associated to ensure that the output is in the LDR range.
