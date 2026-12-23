---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Experimental.GraphView.RectUtils.Inflate.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Experimental.GraphView.RectUtils.Inflate.html"
source_sha256: 2bf996dbcbbe9a10e59c069c19b7119d3c50dbc9c27c457b133f4a80fa2d2119
---

**Experimental**: this API is experimental and might be changed or removed in the future.

# [RectUtils](Experimental.GraphView.RectUtils.md).Inflate

## Declaration

```csharp
public static Rect Inflate(Rect a,
float left,
float top,
float right,
float bottom);
```

### Parameters

| Parameter | Description |
| --- | --- |
| a | The original rectangle. |
| left | The amount to inflate the rectangle towards the left. |
| top | The amount to inflate the rectangle towards the top. |
| right | The amount to inflate the rectangle towards the right. |
| bottom | The amount to inflate the rectangle towards the bottom. |

### Description

Creates and returns an enlarged copy of the specified rectangle. The copy is enlarged by the specified amounts.
