---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.ShaderPropertyFlags.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.ShaderPropertyFlags.html"
source_sha256: 3aa0740e5f60aea19376ed38e8fc11549198df690cc888fe12aa3020eca334be
---

# ShaderPropertyFlags

enumeration

## Declaration

```csharp

```

### Description

Flags that control how a shader property behaves.

When the Unity Editor compiles a ShaderLab script, it assigns shader property flags to its shader properties based on the attributes you assign to those properties. For example, if you add the "[HideInInspector]" attribute to a shader property declaration, Unity sets the [HideInInspector](Rendering.ShaderPropertyFlags.HideInInspector.md) flag when it compiles the script. If you add more than one attribute to a property, the Editor combines the flags using a bitwise OR operation.

### Properties

| Property | Description |
| --- | --- |
| [None](Rendering.ShaderPropertyFlags.None.md) | No flags are set. |
| [HideInInspector](Rendering.ShaderPropertyFlags.HideInInspector.md) | Signifies that Unity hides the property in the default Material Inspector. |
| [PerRendererData](Rendering.ShaderPropertyFlags.PerRendererData.md) | In the Material Inspector, Unity queries the value for this property from the Renderer's MaterialPropertyBlock, instead of from the Material. The value will also appear as read-only. |
| [NoScaleOffset](Rendering.ShaderPropertyFlags.NoScaleOffset.md) | Do not show UV scale/offset fields next to Textures in the default Material Inspector. |
| [Normal](Rendering.ShaderPropertyFlags.Normal.md) | Signifies that values of this property contain Normal (normalized vector) data. |
| [HDR](Rendering.ShaderPropertyFlags.HDR.md) | Signifies that values of this property contain High Dynamic Range (HDR) data. |
| [Gamma](Rendering.ShaderPropertyFlags.Gamma.md) | Signifies that values of this property are in gamma space. If the active color space is linear, Unity converts the values to linear space values. |
| [NonModifiableTextureData](Rendering.ShaderPropertyFlags.NonModifiableTextureData.md) | You cannot edit this Texture property in the default Material Inspector. |
| [MainTexture](Rendering.ShaderPropertyFlags.MainTexture.md) | Signifies that value of this property contains the main texture of the Material. |
| [MainColor](Rendering.ShaderPropertyFlags.MainColor.md) | Signifies that value of this property contains the main color of the Material. |
| [Vector2](Rendering.ShaderPropertyFlags.Vector2.md) | Signifies that this property should be treated like a Vector2 in the default Material Inspector. |
| [Vector3](Rendering.ShaderPropertyFlags.Vector3.md) | Signifies that this property should be treated like a Vector3 in the default Material Inspector. |
