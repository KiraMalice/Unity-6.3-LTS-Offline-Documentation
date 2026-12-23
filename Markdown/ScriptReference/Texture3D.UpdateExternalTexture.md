---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Texture3D.UpdateExternalTexture.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Texture3D.UpdateExternalTexture.html"
source_sha256: 45d76a0ba567dc9b835c8718b560529be2cabb420892fafdaf86e118aa101dfc
---

# [Texture3D](Texture3D.md).UpdateExternalTexture

[Switch to Manual](../Manual/class-Texture3D.md "Go to Texture3D Component in the Manual")

## Declaration

```csharp
public void UpdateExternalTexture(IntPtr nativeTex);
```

### Parameters

| Parameter | Description |
| --- | --- |
| nativeTex | Native 3D texture object. |

### Description

Updates Unity texture to use different native texture object.

This function is mostly useful for [native code plugins](../Manual/native-plugin-interface.md) that create platform specific texture
objects outside of Unity, and need to use these textures in Unity Scenes. For a texture created with [CreateExternalTexture](Texture3D.CreateExternalTexture.md), this function switches to another underlying texture object if/when it changes.  
  
Additional resources: [CreateExternalTexture](Texture3D.CreateExternalTexture.md).
