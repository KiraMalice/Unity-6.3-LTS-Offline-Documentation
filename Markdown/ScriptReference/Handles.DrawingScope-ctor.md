---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Handles.DrawingScope-ctor.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Handles.DrawingScope-ctor.html"
source_sha256: f978dc503a84ff7610e178892f3a55475c19e46224c894a7b1572365536191a4
---

# Handles.DrawingScope Constructor

## Declaration

```csharp
public Handles.DrawingScope(Color color);
```

## Declaration

```csharp
public Handles.DrawingScope(Color color,
Matrix4x4 matrix);
```

## Declaration

```csharp
public Handles.DrawingScope(Matrix4x4 matrix);
```

### Parameters

| Parameter | Description |
| --- | --- |
| matrix | The matrix to use for displaying [Handles](Handles.md) inside the scope block. |
| color | The color to use for displaying [Handles](Handles.md) inside the scope block. |

### Description

Create a new DrawingScope and set [Handles.color](Handles-color.md) and/or [Handles.matrix](Handles-matrix.md) to the specified values.
