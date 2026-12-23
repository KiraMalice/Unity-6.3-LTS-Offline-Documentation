---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.ResourcePathsAttribute-ctor.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.ResourcePathsAttribute-ctor.html"
source_sha256: 93e94f2e11b481a51cfdf5eba44303ec14d969c4638bfc53fc6d8cb79f23b262
---

# ResourcePathsAttribute Constructor

## Declaration

```csharp
public ResourcePathsAttribute(string[] paths,
Rendering.SearchType location);
```

### Parameters

| Parameter | Description |
| --- | --- |
| paths | Paths targetting the resources |
| location | The lookup method |

### Description

Creates a new ResourcePathsAttribute for an array's elements by specifying each resource. Defaults to Project resource path location.
