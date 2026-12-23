---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.ResourceFormattedPathsAttribute.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.ResourceFormattedPathsAttribute.html"
source_sha256: e1425ae22474861b979a0347db12f133726154f1d0a2b3977633accf8d10b533
---

# ResourceFormattedPathsAttribute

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
| [ResourceFormattedPathsAttribute](Rendering.ResourceFormattedPathsAttribute-ctor.md) | Creates a new ResourceFormattedPathsAttribute for an array's elements using formatted path names. |

### Inherited Members

### Properties

| Property | Description |
| --- | --- |
| [isField](Rendering.ResourcePathsBaseAttribute-isField.md) | Disambiguish array of 1 element and fields. As we don't store it at runtime, you cannot rely on this property for runtime operation. |
| [location](Rendering.ResourcePathsBaseAttribute-location.md) | The lookup method. As we don't store it at runtime, you cannot rely on this property for runtime operation. |
| [paths](Rendering.ResourcePathsBaseAttribute-paths.md) | Search paths. As we don't store it at runtime, you cannot rely on this property for runtime operation. |
