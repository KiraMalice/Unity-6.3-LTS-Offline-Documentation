---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.Loading.ContentSceneParameters-autoIntegrate.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.Loading.ContentSceneParameters-autoIntegrate.html"
source_sha256: 41eeb00ddec61fe626b5b2222ece507151433af569176ab8e7074d2549aba6ef
---

# [ContentSceneParameters](Unity.Loading.ContentSceneParameters.md).autoIntegrate

## Declaration

```csharp
public bool autoIntegrate;
```

### Description

True if the scene should be automatically integrated after the load completes. If this is set to false, the user must call [ContentSceneFile.IntegrateAtEndOfFrame](Unity.Loading.ContentSceneFile.IntegrateAtEndOfFrame.md) when they are ready to integrate.
