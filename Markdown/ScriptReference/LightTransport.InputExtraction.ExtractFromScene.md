---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LightTransport.InputExtraction.ExtractFromScene.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LightTransport.InputExtraction.ExtractFromScene.html"
source_sha256: e914364e4132c66a519537886178bf3ecdd5daac1c5bf90bb9ed819028b860db
---

# [InputExtraction](LightTransport.InputExtraction.md).ExtractFromScene

## Declaration

```csharp
public static bool ExtractFromScene(out LightTransport.InputExtraction.BakeInput bakeInput,
bool probesOnly);
```

## Declaration

```csharp
public static bool ExtractFromScene(out LightTransport.InputExtraction.BakeInput bakeInput);
```

### Parameters

| Parameter | Description |
| --- | --- |
| bakeInput | Output parameter that receives the extracted scene data. |
| probesOnly | Whether to only extract data needed for baking probes. Setting this to false will skip lightmap packing. |

### Returns

**bool**
True if extraction completed successfully, false if errors occurred.

### Description

Extracts all relevant scene data for light transport calculations from the currently open scenes.

This method scans all currently open scenes and extracts objects that affect global illumination calculations. It processes:  
  
**Geometry:**
- [MeshRenderer](MeshRenderer.md) components with static flags or "Contribute GI" enabled.
- [Terrain](Terrain.md) objects with baked lighting enabled, including trees.
- Associated [Material](Material.md) properties and textures.  
  
**Lighting:**
- [Light](Light.md) components configured for baked or mixed lighting.
- Environment lighting and skybox settings.
- Light probe groups ([LightProbeGroup](LightProbeGroup.md)).  
  
**Output Data:**
The resulting [BakeInput](LightTransport.InputExtraction.BakeInput.md) contains preprocessed data ready for PopulateWorld. Objects not marked as static or not affecting GI are automatically excluded.  
  
**Performance Note:** This operation can be expensive for large scenes as it processes all geometry and builds internal data structures.

```csharp
// Extract scene data for baking
bool extractionSuccess = InputExtraction.ExtractFromScene(out var bakeInput);
if (!extractionSuccess)
{
    Debug.LogError("Failed to extract scene data for light baking");
    return;
}

// Proceed with context creation and world population
using var context = new RadeonRaysContext();
context.Initialize();
var world = new RadeonRaysWorld();
using var progress = new BakeProgressState();

bool populateSuccess = InputExtraction.PopulateWorld(bakeInput, progress, context, world);
Assert.IsTrue(populateSuccess);
```
