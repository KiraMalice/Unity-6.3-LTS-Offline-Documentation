---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Experimental.GraphView.Scope.AcceptsElement.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Experimental.GraphView.Scope.AcceptsElement.html"
source_sha256: da4513f44f7d3323e2608c84f4aedc369891ec3dc6d7bae86fff2f91c0c01a9f
---

**Experimental**: this API is experimental and might be changed or removed in the future.

# [Scope](Experimental.GraphView.Scope.md).AcceptsElement

## Declaration

```csharp
public bool AcceptsElement(Experimental.GraphView.GraphElement element,
ref string reasonWhyNotAccepted);
```

### Parameters

| Parameter | Description |
| --- | --- |
| element | The element to add. |
| reasonWhyNotAccepted | The reason why the specified element cannot be added to the Scope. |

### Returns

**bool**
Returns true if the specified element is accepted by the Scope. Returns false otherwise.

### Description

Whether the GraphElement can be added to this scope.
