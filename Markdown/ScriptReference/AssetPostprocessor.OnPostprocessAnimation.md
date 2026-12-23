---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AssetPostprocessor.OnPostprocessAnimation.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AssetPostprocessor.OnPostprocessAnimation.html"
source_sha256: 91864f12dec2fdbb8199696150ad38a4fd525a1bb43a7bbd941da4898654eef3
---

# [AssetPostprocessor](AssetPostprocessor.md).OnPostprocessAnimation(GameObject, AnimationClip)

## Declaration

```csharp

```

### Parameters

| Parameter | Description |
| --- | --- |
| root | The root GameObject of the imported Asset. |
| clip | The current animation clip. |

### Description

This function is called when an AnimationClip has finished importing.

This function is called for every AnimationClip in an imported asset file. This lets you modify the imported AnimationClip before it is written to disk.
