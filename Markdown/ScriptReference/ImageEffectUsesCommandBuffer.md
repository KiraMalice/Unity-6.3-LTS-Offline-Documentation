---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ImageEffectUsesCommandBuffer.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ImageEffectUsesCommandBuffer.html"
source_sha256: 0f30a6bc636bb5e97f21c02c45d7b9a9a88d19cac21fa17e55bad727888b4bbe
---

# ImageEffectUsesCommandBuffer

class in
UnityEngine

/

Implemented in:[UnityEngine.CoreModule](UnityEngine.CoreModule.md)

## Declaration

```csharp

```

### Description

Use this attribute when image effects are implemented using Command Buffers.

When you use this attribute, Unity renders the Scene into a RenderTexture instead of the actual target. Please note that Camera.forceIntoRenderTexture may have the same effect, but only in some cases.
