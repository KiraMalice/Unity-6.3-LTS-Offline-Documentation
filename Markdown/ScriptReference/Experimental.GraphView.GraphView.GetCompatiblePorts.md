---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Experimental.GraphView.GraphView.GetCompatiblePorts.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Experimental.GraphView.GraphView.GetCompatiblePorts.html"
source_sha256: ee4af750b30e0a15b358bb8dee8f0603e2c2b8b581484dc4fdfba6452be9fb1d
---

**Experimental**: this API is experimental and might be changed or removed in the future.

# [GraphView](Experimental.GraphView.GraphView.md).GetCompatiblePorts

## Declaration

```csharp
public List<Port> GetCompatiblePorts(Experimental.GraphView.Port startPort,
Experimental.GraphView.NodeAdapter nodeAdapter);
```

### Parameters

| Parameter | Description |
| --- | --- |
| startPort | Start port to validate against. |
| nodeAdapter | Node adapter. |

### Returns

**List<Port>**
List of compatible ports.

### Description

Get all ports compatible with given port.
