---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LowLevelPhysics2D.PhysicsComposer-layerHandles.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LowLevelPhysics2D.PhysicsComposer-layerHandles.html"
source_sha256: 6ed027aca732c1ad46a6a7ecb07f4b59e74cd597b3d5984d2d3e6cdd0a9c839b
---

# [PhysicsComposer](LowLevelPhysics2D.PhysicsComposer.md).layerHandles

## Declaration

```csharp
public NativeArray<LayerHandle> layerHandles;
```

### Returns

**NativeArray<LayerHandle>**
A NativeArray of all the layer handles added to the composer. This NativeArray must be disposed of after use otherwise leaks will occur. The exception to this is if the array is empty.

### Description

Get the layer handles added to the Physics Composer.
