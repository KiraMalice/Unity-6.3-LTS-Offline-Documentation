---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LightTransport.InputExtraction.BakeInput.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LightTransport.InputExtraction.BakeInput.html"
source_sha256: 6bb1e802af5dedb2c3e8775c4f2c61f9097035f151c0b854c1f4e784e6da9000
---

# BakeInput

class in
UnityEngine.LightTransport

## Declaration

```csharp

```

### Description

Container for scene data to be used for light transport calculations.

An opaque data structure containing all scene information needed for light baking calculations, including geometry, materials, lights, and probe positions. This object is created by [InputExtraction.ExtractFromScene](LightTransport.InputExtraction.ExtractFromScene.md) and consumed by [InputExtraction.PopulateWorld](LightTransport.InputExtraction.PopulateWorld.md).  
  
 The BakeInput contains:  
  
 - Mesh geometry and material data.
- Light source information.
- Terrain height maps and hole maps.
- Instance transformation data.
- Lighting related settings.
- Light probe group positions.  
  
 Additional resources: [InputExtraction.ExtractFromScene](LightTransport.InputExtraction.ExtractFromScene.md), [InputExtraction.PopulateWorld](LightTransport.InputExtraction.PopulateWorld.md).

### Public Methods

| Method | Description |
| --- | --- |
| [AddProbeRequest](LightTransport.InputExtraction.BakeInput.AddProbeRequest.md) | Adds a ProbeBakeRequest to the BakeInput. |
| [GetOcclusionLightIndices](LightTransport.InputExtraction.BakeInput.GetOcclusionLightIndices.md) | Retrieves the occlusion light indices from the BakeInput. |
| [GetProbePositions](LightTransport.InputExtraction.BakeInput.GetProbePositions.md) | Retrieves the probe positions from the BakeInput. |
| [SetOcclusionLightIndices](LightTransport.InputExtraction.BakeInput.SetOcclusionLightIndices.md) | Sets the occlusion light indices on the BakeInput. |
| [SetProbePositions](LightTransport.InputExtraction.BakeInput.SetProbePositions.md) | Sets the probe positions on the BakeInput. |
