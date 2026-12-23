---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Experimental.GraphView.Port.Create.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Experimental.GraphView.Port.Create.html"
source_sha256: 2eab95fefbc03d73ea55f5a7c442d8f3138dbbcfd0c061248becec2ba72d045b
---

**Experimental**: this API is experimental and might be changed or removed in the future.

# [Port](Experimental.GraphView.Port.md).Create

## Declaration

```csharp
public static Experimental.GraphView.Port Create(Experimental.GraphView.Orientation orientation,
Experimental.GraphView.Direction direction,
Experimental.GraphView.Port.Capacity capacity,
Type type);
```

## Declaration

```csharp

```

### Parameters

| Parameter | Description |
| --- | --- |
| presenter | (obsolete). |
| orientation | Orientation. |
| direction | Direction. |
| capacity | Multi vs. Single. |
| type | Port data type. |

### Returns

**Port**
The new port.

### Description

Factory method for creating a port.
