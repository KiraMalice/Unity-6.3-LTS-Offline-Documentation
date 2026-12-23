---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.SphericalHarmonicsL2.AddDirectionalLight.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.SphericalHarmonicsL2.AddDirectionalLight.html"
source_sha256: 90c416a6e4b874a7ac6f6028db53fe7a544e07e83e288f8e73be64b038db27de
---

# [SphericalHarmonicsL2](Rendering.SphericalHarmonicsL2.md).AddDirectionalLight

## Declaration

```csharp
public void AddDirectionalLight(Vector3 direction,
Color color,
float intensity);
```

### Parameters

| Parameter | Description |
| --- | --- |
| direction | The direction from the light probe to the light. The vector should be normalized for correct results. |
| color | The color of the light. |
| intensity | The intensity of the light. |

### Description

Add a directional light to the spherical harmonics.

If the spherical harmonics represent a light probe, this function adds a directional light into the light probe data.
