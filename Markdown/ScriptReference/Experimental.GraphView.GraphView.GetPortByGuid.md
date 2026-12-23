---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Experimental.GraphView.GraphView.GetPortByGuid.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Experimental.GraphView.GraphView.GetPortByGuid.html"
source_sha256: 5801e9b1a608b2166a2e946c08b2625fcf13e6d36ddb8f34706bcad79b383559
---

**Experimental**: this API is experimental and might be changed or removed in the future.

# [GraphView](Experimental.GraphView.GraphView.md).GetPortByGuid

## Declaration

```csharp
public Experimental.GraphView.Port GetPortByGuid(string guid);
```

### Parameters

| Parameter | Description |
| --- | --- |
| guid | The GUID. |

### Returns

**Port**
The first port found with given GUID. Null if none found.

### Description

Get port by its GUID.
