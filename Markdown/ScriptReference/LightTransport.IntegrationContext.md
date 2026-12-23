---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LightTransport.IntegrationContext.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LightTransport.IntegrationContext.html"
source_sha256: 1176804a530a6ae5e67dcb200e8af18a76c906ad114328ed69fbff0c34d2db2d
---

# IntegrationContext

class in
UnityEngine.LightTransport

## Declaration

```csharp

```

### Description

Container for integration-specific data and state shared across multiple light transport calculations.

This class contains persistent data that can be shared among different invocations of light transport integrators. It serves as a container for cached computations, acceleration structures, and other data that can be reused to improve performance across multiple integration passes.  
  
 **Usage Notes:**  
  
 - Most user code will not need to create IntegrationContext objects directly.
- Contexts are typically managed by [IWorld](LightTransport.IWorld.md) implementations.
- Manual context creation is only needed for advanced integration scenarios.  
  
 Reusing an IntegrationContext across multiple integrator operations can significantly improve performance by avoiding redundant preprocessing and data structure rebuilding.

### Constructors

| Constructor | Description |
| --- | --- |
| [IntegrationContext](LightTransport.IntegrationContext-ctor.md) | Create a new Integration context. |

### Public Methods

| Method | Description |
| --- | --- |
| [Dispose](LightTransport.IntegrationContext.Dispose.md) | Perform a dispose operation. |
