---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.ResourcePathsAttribute.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.ResourcePathsAttribute.html"
source_sha256: 308676b33a58e05e9d67409dd27f1da06e81635ec8f959afbdd260572f15dd28
---

# ResourcePathsAttribute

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

Attribute specifying information about the paths where these resources are located.

This is only used in the editor and doesn't have any effect at runtime.
See [IRenderPipelineResources](Rendering.IRenderPipelineResources.md) for usage.

### Constructors

| Constructor | Description |
| --- | --- |
| [ResourcePathsAttribute](Rendering.ResourcePathsAttribute-ctor.md) | Creates a new ResourcePathsAttribute for an array's elements by specifying each resource. Defaults to Project resource path location. |

### Inherited Members

### Properties

| Property | Description |
| --- | --- |
| [isField](Rendering.ResourcePathsBaseAttribute-isField.md) | Disambiguish array of 1 element and fields. As we don't store it at runtime, you cannot rely on this property for runtime operation. |
| [location](Rendering.ResourcePathsBaseAttribute-location.md) | The lookup method. As we don't store it at runtime, you cannot rely on this property for runtime operation. |
| [paths](Rendering.ResourcePathsBaseAttribute-paths.md) | Search paths. As we don't store it at runtime, you cannot rely on this property for runtime operation. |
