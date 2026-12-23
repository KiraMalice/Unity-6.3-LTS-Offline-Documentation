---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Handles.SizeFunction.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Handles.SizeFunction.html"
source_sha256: 5cb49fa0217e6f8b80afbfaa2ca57b480595a979cf083038bdf19ccf3aef0058
---

# [Handles](Handles.md).SizeFunction

## Declaration

```csharp
public delegate float SizeFunction(Vector3 position);
```

### Parameters

| Parameter | Description |
| --- | --- |
| position | The current position of the handle in the space of [Handles.matrix](Handles-matrix.md). |

### Description

A delegate type for getting a handle's size based on its current position.
