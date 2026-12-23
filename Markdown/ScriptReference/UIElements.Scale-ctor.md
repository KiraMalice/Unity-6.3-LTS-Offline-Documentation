---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.Scale-ctor.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.Scale-ctor.html"
source_sha256: b3e01be1f9c9a38e4ce8c875549070fb44d621283963908bdc9891703d7aed11
---

# Scale Constructor

## Declaration

```csharp
public Scale(Vector2 scale);
```

### Description

Creates a new Scale from a [Vector2](Vector2.md).

---

## Declaration

```csharp
public Scale(Vector3 scale);
```

### Description

Creates a new Scale from a [Vector3](Vector3.md).

Scaling in the Z axis is currently unsupported. Consequently, if a Z value different
than 1.0f is provided, a warning is issued and the Z value is forced to 1.0f.
