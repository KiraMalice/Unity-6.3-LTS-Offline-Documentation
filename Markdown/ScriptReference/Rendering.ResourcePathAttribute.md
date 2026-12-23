---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.ResourcePathAttribute.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.ResourcePathAttribute.html"
source_sha256: 9715540a9af628d41482b0595d964ed6805509912a1cd3b5d2a960418783efb7
---

# ResourcePathAttribute

class in
UnityEngine.Rendering

/

Inherits from:[Rendering.ResourcePathsBaseAttribute](Rendering.ResourcePathsBaseAttribute.md)

/

Implemented in:[UnityEngine.CoreModule](UnityEngine.CoreModule.md)

## Declaration

```csharp

```

### Description

This attribute is used to describe what path to the asset should be used.

This is only used in the editor and doesn't have any effect at runtime.
See [IRenderPipelineResources](Rendering.IRenderPipelineResources.md) for usage.

### Constructors

| Constructor | Description |
| --- | --- |
| [ResourcePathAttribute](Rendering.ResourcePathAttribute-ctor.md) | Creates a new ResourcePathAttribute for a single resource. Defaults to Project resource path location. |

### Inherited Members

### Properties

| Property | Description |
| --- | --- |
| [isField](Rendering.ResourcePathsBaseAttribute-isField.md) | Disambiguish array of 1 element and fields. As we don't store it at runtime, you cannot rely on this property for runtime operation. |
| [location](Rendering.ResourcePathsBaseAttribute-location.md) | The lookup method. As we don't store it at runtime, you cannot rely on this property for runtime operation. |
| [paths](Rendering.ResourcePathsBaseAttribute-paths.md) | Search paths. As we don't store it at runtime, you cannot rely on this property for runtime operation. |
