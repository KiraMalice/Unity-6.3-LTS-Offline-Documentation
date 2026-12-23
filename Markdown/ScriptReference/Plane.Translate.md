---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Plane.Translate.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Plane.Translate.html"
source_sha256: 30a8e56091db9763772518c9199b2dcc23d0cf7e16d910fba30a0a9af5a73b96
---

# [Plane](Plane.md).Translate

## Declaration

```csharp
public static Plane Translate(Plane plane,
Vector3 translation);
```

### Parameters

| Parameter | Description |
| --- | --- |
| plane | The plane to move in space. |
| translation | The offset in space to move the plane with. |

### Returns

**Plane**
The translated plane.

### Description

Returns a copy of the given plane that is moved in space by the given `translation`.

---

## Declaration

```csharp
public void Translate(Vector3 translation);
```

### Parameters

| Parameter | Description |
| --- | --- |
| translation | The offset in space to move the plane with. |

### Description

Moves the plane in space by the `translation` vector.
