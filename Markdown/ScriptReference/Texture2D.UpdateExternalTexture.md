---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Texture2D.UpdateExternalTexture.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Texture2D.UpdateExternalTexture.html"
source_sha256: 2d397081024dc6cfa37710b7a5505f5bf2cfbcb7d4f9c5e5d567655f1d5332d0
---

# [Texture2D](Texture2D.md).UpdateExternalTexture

## Declaration

```csharp
public void UpdateExternalTexture(IntPtr nativeTex);
```

### Parameters

| Parameter | Description |
| --- | --- |
| nativeTex | Native 2D texture object. |

### Description

Updates Unity texture to use different native texture object.

This function is mostly useful for [native code plugins](../Manual/native-plugin-interface.md) that create platform specific texture
objects outside of Unity, and need to use these textures in Unity Scenes. For a texture created with [CreateExternalTexture](Texture2D.CreateExternalTexture.md), this function switches to another underlying texture object if/when it changes.  
  
Additional resources: [CreateExternalTexture](Texture2D.CreateExternalTexture.md).
