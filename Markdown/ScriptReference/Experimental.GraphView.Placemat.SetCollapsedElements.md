---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Experimental.GraphView.Placemat.SetCollapsedElements.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Experimental.GraphView.Placemat.SetCollapsedElements.html"
source_sha256: e2f24f13ed60ff94c284cf38c917d46972c55deaf2d4486326ce5d6e35723f42
---

**Experimental**: this API is experimental and might be changed or removed in the future.

# [Placemat](Experimental.GraphView.Placemat.md).SetCollapsedElements

## Declaration

```csharp
protected void SetCollapsedElements(IEnumerable<GraphElement> collapsedElements);
```

### Parameters

| Parameter | Description |
| --- | --- |
| collapsedElements | The list of elements to mark as collapsed. |

### Description

Sets the list of collapsed elements. This method is not meant to be called.

The purpose of this method is to be overridden in a derived class. This method is called when a list of elements are collapsed.
