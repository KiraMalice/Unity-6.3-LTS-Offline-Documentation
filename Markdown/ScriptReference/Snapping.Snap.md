---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Snapping.Snap.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Snapping.Snap.html"
source_sha256: 35316d681c4a65060031c79afd6ef75989a749513c3a45e30c51c517a752e299
---

# [Snapping](Snapping.md).Snap

## Declaration

```csharp
public static float Snap(float val,
float snap);
```

### Parameters

| Parameter | Description |
| --- | --- |
| val | The value to round. |
| snap | The increment to round to. |

### Returns

**float**
The rounded value.

### Description

Rounds `value` to the closest multiple of `snap`.

---

## Declaration

```csharp
public static Vector2 Snap(Vector2 val,
Vector2 snap);
```

### Parameters

| Parameter | Description |
| --- | --- |
| val | The value to round. |
| snap | The increment to round to. |

### Returns

**Vector2**
The rounded value.

### Description

Rounds `value` to the closest multiple of `snap`.

---

## Declaration

```csharp
public static Vector3 Snap(Vector3 val,
Vector3 snap,
SnapAxis axis);
```

### Parameters

| Parameter | Description |
| --- | --- |
| val | The value to round. |
| snap | The increment to round to. |
| axis | Restrict snapping to the components on these axes. |

### Returns

**Vector3**
The rounded value.

### Description

Rounds `value` to the closest multiple of `snap`.
