---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.ResourceFormattedPathsAttribute-ctor.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.ResourceFormattedPathsAttribute-ctor.html"
source_sha256: 9c3faee2a393408fafb241f1217e1e6cb021acc64efcfe7b8900014aba93e83a
---

# ResourceFormattedPathsAttribute Constructor

## Declaration

```csharp
public ResourceFormattedPathsAttribute(string pathFormat,
int rangeMin,
int rangeMax,
Rendering.SearchType location);
```

### Parameters

| Parameter | Description |
| --- | --- |
| pathFormat | The format used for the path with a varying index. |
| rangeMin | The varying index start value (included) |
| rangeMax | The varying index end value (excluded) |
| location | Specify if the given paths are from the builtin, builtinExtra or project resources. |

### Description

Creates a new ResourceFormattedPathsAttribute for an array's elements using formatted path names.
