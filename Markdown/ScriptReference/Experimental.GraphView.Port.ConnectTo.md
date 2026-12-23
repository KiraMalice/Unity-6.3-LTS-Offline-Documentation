---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Experimental.GraphView.Port.ConnectTo.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Experimental.GraphView.Port.ConnectTo.html"
source_sha256: bfbd2355f5f9c6c50e10f81050f7ae4fefb7571eeac6df52705865a1710047dd
---

**Experimental**: this API is experimental and might be changed or removed in the future.

# [Port](Experimental.GraphView.Port.md).ConnectTo

## Declaration

```csharp
public Experimental.GraphView.Edge ConnectTo(Experimental.GraphView.Port other);
```

### Parameters

| Parameter | Description |
| --- | --- |
| other | Other port to connect to. |

### Returns

**Edge**
Newly created edge.

### Description

Creates an edge between this port and the 'other' port.

The new edge still needs to be added to the graph.

---

## Declaration

```csharp
public T ConnectTo(Experimental.GraphView.Port other);
```

### Parameters

| Parameter | Description |
| --- | --- |
| other | Other port to connect to. |

### Returns

**T**
Newly created edge.

### Description

Creates an edge between this port and the 'other' port.

The new edge still needs to be added to the graph.
