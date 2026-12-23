---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Experimental.GraphView.GraphView.GraphViewChanged.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Experimental.GraphView.GraphView.GraphViewChanged.html"
source_sha256: 5f19256744a36a8d7c6417ec53d0042c47f4457e9da179cb2633a74fc66a1bf1
---

**Experimental**: this API is experimental and might be changed or removed in the future.

# [GraphView](Experimental.GraphView.GraphView.md).GraphViewChanged

## Declaration

```csharp
public delegate Experimental.GraphView.GraphViewChange GraphViewChanged(Experimental.GraphView.GraphViewChange graphViewChange);
```

### Parameters

| Parameter | Description |
| --- | --- |
| graphViewChange | The change struct. |

### Description

Delegate used to indicate a change in GraphView usualy done by a Manipulator.

You can return the struct as-is or you can modify the lists to change what GraphView will perform.
