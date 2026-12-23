---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.ResourcePathsBaseAttribute.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.ResourcePathsBaseAttribute.html"
source_sha256: 4e701f8a29cc12f12951040db51507df4534c32eb00ac993f5f65fbf22b5efa1
---

# ResourcePathsBaseAttribute

class in
UnityEngine.Rendering

/

Implemented in:[UnityEngine.CoreModule](UnityEngine.CoreModule.md)

## Declaration

```csharp

```

### Description

This abstract attribute is used to describe what path to the asset should be used.

This is used in class implementing [IRenderPipelineResources](Rendering.IRenderPipelineResources.md).
It only keep given data in its constructor in Editor context. At runtime, no memory is used.

### Properties

| Property | Description |
| --- | --- |
| [isField](Rendering.ResourcePathsBaseAttribute-isField.md) | Disambiguish array of 1 element and fields. As we don't store it at runtime, you cannot rely on this property for runtime operation. |
| [location](Rendering.ResourcePathsBaseAttribute-location.md) | The lookup method. As we don't store it at runtime, you cannot rely on this property for runtime operation. |
| [paths](Rendering.ResourcePathsBaseAttribute-paths.md) | Search paths. As we don't store it at runtime, you cannot rely on this property for runtime operation. |
