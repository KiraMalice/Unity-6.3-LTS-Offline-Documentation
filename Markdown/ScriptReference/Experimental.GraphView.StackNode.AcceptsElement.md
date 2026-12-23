---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Experimental.GraphView.StackNode.AcceptsElement.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Experimental.GraphView.StackNode.AcceptsElement.html"
source_sha256: fa76cf156784d3abeb76e689f62bbf8fe6b4aec016163ca3f31e90a6932c7cfb
---

**Experimental**: this API is experimental and might be changed or removed in the future.

# [StackNode](Experimental.GraphView.StackNode.md).AcceptsElement

## Declaration

```csharp
protected bool AcceptsElement(Experimental.GraphView.GraphElement element,
ref int proposedIndex,
int maxIndex);
```

### Parameters

| Parameter | Description |
| --- | --- |
| element | The element to add. |
| proposedIndex | The index where the element would be added. This index can be overwritten. |
| maxIndex | The maximum value of the index. |

### Returns

**bool**
Returns true if the specified GraphElement can be added. Returns false otherwise.

### Description

Checks whether the specified GraphElement can be added to this StackNode.
