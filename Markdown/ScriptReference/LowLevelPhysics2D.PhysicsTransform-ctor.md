---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LowLevelPhysics2D.PhysicsTransform-ctor.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LowLevelPhysics2D.PhysicsTransform-ctor.html"
source_sha256: c3d311d8cf7a95ee11d6b7cd81c08d469c8ab5e6418fdf1858e7f2f1683904de
---

# PhysicsTransform Constructor

## Declaration

```csharp
public PhysicsTransform();
```

### Description

Create an identity transform.

---

## Declaration

```csharp
public PhysicsTransform(Vector2 position);
```

### Parameters

| Parameter | Description |
| --- | --- |
| position | The translation for the transformation. |

### Description

Create a transformation with the specified translation and no rotation.

---

## Declaration

```csharp
public PhysicsTransform(Vector2 position,
LowLevelPhysics2D.PhysicsRotate rotation);
```

### Parameters

| Parameter | Description |
| --- | --- |
| position | The translation for the transformation. |
| rotation | The rotation for the transformation. |

### Description

Create a transformation with the specified translation and rotation.
