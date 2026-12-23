---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LightTransport.InputExtraction.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LightTransport.InputExtraction.html"
source_sha256: 6172f65b556a5130eab3084413b59a23dbb165ca821a9e1c40b68d1c28acf2b1
---

# InputExtraction

class in
UnityEngine.LightTransport

## Declaration

```csharp

```

### Description

Provides methods for extracting scene data and populating integration worlds for use in light transport calculations.

The InputExtraction class serves as the primary interface for converting Unity scene data into formats suitable for light transport calculations. It extracts geometry, materials, lights, settings, and light probe information from open scenes and prepares them for use with integrators.  
  
This class is essential for:

- Converting Unity scenes to light transport input data structures.
- Preparing acceleration structures for ray tracing.
- Preparing input data for various light probe integrators.

The extracted data can be used with the GPU-accelerated ([RadeonRaysContext](LightTransport.RadeonRaysContext.md)) implementation.

### Static Methods

| Method | Description |
| --- | --- |
| [ComputeOcclusionLightIndicesFromBakeInput](LightTransport.InputExtraction.ComputeOcclusionLightIndicesFromBakeInput.md) | Determines the most influential lights for occlusion calculations at each probe position. |
| [ExtractFromScene](LightTransport.InputExtraction.ExtractFromScene.md) | Extracts all relevant scene data for light transport calculations from the currently open scenes. |
| [GetShadowmaskChannelsFromLightIndices](LightTransport.InputExtraction.GetShadowmaskChannelsFromLightIndices.md) | Retrieves the shadowmask channel assignments for specified mixed lights. |
| [PopulateWorld](LightTransport.InputExtraction.PopulateWorld.md) | Converts extracted scene data into optimized data structures for light transport calculations. |
