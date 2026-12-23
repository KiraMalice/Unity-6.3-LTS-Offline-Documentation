---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Experimental.GraphView.Group.AcceptsElement.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Experimental.GraphView.Group.AcceptsElement.html"
source_sha256: 7da5e510801f3e216745acd437a95944087aada1198d35b17d015d09f4306137
---

**Experimental**: this API is experimental and might be changed or removed in the future.

# [Group](Experimental.GraphView.Group.md).AcceptsElement

## Declaration

```csharp
public bool AcceptsElement(Experimental.GraphView.GraphElement element,
ref string reasonWhyNotAccepted);
```

### Parameters

| Parameter | Description |
| --- | --- |
| element | The element to add. |
| reasonWhyNotAccepted | The reason that indicates why the element is not accepted. |

### Returns

**bool**
Returns false if the specified element is a scope or group. Otherwise returns true.

### Description

Whether an element can be added to this group.
