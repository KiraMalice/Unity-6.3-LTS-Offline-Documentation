---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Experimental.GraphView.GraphView.GetElementByGuid.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Experimental.GraphView.GraphView.GetElementByGuid.html"
source_sha256: 8cc3455ce4157d59b80e42fd1b53cdf4e73f28b38425287ac4ca2b63885e2585
---

**Experimental**: this API is experimental and might be changed or removed in the future.

# [GraphView](Experimental.GraphView.GraphView.md).GetElementByGuid

## Declaration

```csharp
public Experimental.GraphView.GraphElement GetElementByGuid(string guid);
```

### Parameters

| Parameter | Description |
| --- | --- |
| guid | The GUID. |

### Returns

**GraphElement**
The first element with the given GUID, within all of GraphView, not just elements contained in layers. Null if none found.

### Description

Get any element with a given GUID.
