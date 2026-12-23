---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LightTransport.InputExtraction.PopulateWorld.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LightTransport.InputExtraction.PopulateWorld.html"
source_sha256: a9dbd6f05569d248194cbb40d53656c1ef8dd8b14736cdb71c20e2f0f145e8d1
---

# [InputExtraction](LightTransport.InputExtraction.md).PopulateWorld

## Declaration

```csharp
public static bool PopulateWorld(LightTransport.InputExtraction.BakeInput bakeInput,
LightTransport.BakeProgressState progress,
LightTransport.IDeviceContext context,
LightTransport.IWorld world);
```

### Parameters

| Parameter | Description |
| --- | --- |
| bakeInput | Scene data extracted using ExtractFromScene. |
| progress | Progress tracking object for monitoring world population status. |
| context | Device context that will be used for light transport calculations. |
| world | World object to populate with the processed scene data. |

### Returns

**bool**
True if world population completed successfully, false if errors occurred.

### Description

Converts extracted scene data into optimized data structures for light transport calculations.

This method transforms the raw scene data from [BakeInput](LightTransport.InputExtraction.BakeInput.md) into optimized data structures suitable for ray tracing and light integration. The process includes:  
  
**Data Processing:**

- Building spatial acceleration structures (BVHs) for fast ray intersection.
- Uploading geometry data to device memory.
- Preprocessing materials and textures.
- Setting up light data structures for efficient queries.

**Device Compatibility:**
  
  
The populated world is optimized for the specific device context:
- GPU contexts: Data uploaded to GPU memory with optimized layouts.
- CPU contexts: Data organized for SIMD processing and cache efficiency.  
  
**Performance Impact:**  
  
This operation can take significant time for complex scenes as it involves:
- Geometry preprocessing and optimization.
- Memory allocations and data transfers.
- Acceleration structure construction.
- Shader compilation (on first use).  
  
The populated world can be reused across multiple integrators for efficiency.

```csharp
// Complete workflow: extract scene data and populate world
bool extractResult = InputExtraction.ExtractFromScene(out var bakeInput);
Assert.IsTrue(extractResult, "Scene extraction failed");

// Create device context and world
using var context = new RadeonRaysContext();
bool initResult = context.Initialize();
Assert.IsTrue(initResult, "Failed to initialize RadeonRays context");

var world = new RadeonRaysWorld();

// Set up progress monitoring
using var progress = new BakeProgressState();
progress.SetTotalWorkSteps(1000); // Estimate based on scene complexity

// Populate world with extracted data
bool populateResult = InputExtraction.PopulateWorld(bakeInput, progress, context, world);

if (!populateResult)
{
    Debug.LogError("Failed to populate world with scene data");
    return;
}

// World is now ready for integration operations
var integrator = new RadeonRaysProbeIntegrator();
integrator.Prepare(context, world, probePositions, 0.1f, 2);

// Proceed with lighting calculations
var result = integrator.IntegrateDirectRadiance(context, 0, probeCount, 1024, false, outputBuffer);
```
