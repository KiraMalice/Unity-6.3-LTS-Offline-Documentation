---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.ResourcePathAttribute-ctor.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.ResourcePathAttribute-ctor.html"
source_sha256: f6310c982a5b860a771ddb85ec6c4ac74162aaddaf953868f0f94e338e9619e2
---

# ResourcePathAttribute Constructor

## Declaration

```csharp
public ResourcePathAttribute(string path,
Rendering.SearchType location);
```

### Parameters

| Parameter | Description |
| --- | --- |
| location | Specify if the given paths are from the builtin, builtinExtra or project resources. |
| path | Path targetting the resource |

### Description

Creates a new ResourcePathAttribute for a single resource. Defaults to Project resource path location.
