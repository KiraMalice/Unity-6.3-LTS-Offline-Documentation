---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Handles.SnapValue.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Handles.SnapValue.html"
source_sha256: d9df0c49a7f036f0026c20bcc3998058f09a0a65363d42b274d8dc5d02810b1b
---

# [Handles](Handles.md).SnapValue

## Declaration

```csharp
public static float SnapValue(float value,
float snap);
```

### Parameters

| Parameter | Description |
| --- | --- |
| value | The value to snap. |
| snap | The increment to snap to. |

### Returns

**float**
If snapping is [active](Handles-active.md), rounds `value` to the closest multiple of `snap` (snap can only be positive).

### Description

Rounds `value` to the closest multiple of `snap` if snapping is [active](Handles-active.md). Note that snap can only be positive.

---

## Declaration

```csharp
public static Vector3 SnapValue(Vector3 value,
Vector3 snap);
```

### Parameters

| Parameter | Description |
| --- | --- |
| value | The value to snap. |
| snap | The increment to snap to. |

### Returns

**Vector3**
If snapping is [active](Handles-active.md), rounds `value` to the closest multiple of `snap` (snap can only be positive).

### Description

Rounds `value` to the closest multiple of `snap` if snapping is [active](Handles-active.md). Note that snap can only be positive.

---

## Declaration

```csharp
public static Vector2 SnapValue(Vector2 value,
Vector2 snap);
```

### Parameters

| Parameter | Description |
| --- | --- |
| value | The value to snap. |
| snap | The increment to snap to. |

### Returns

**Vector2**
If snapping is [active](Handles-active.md), rounds `value` to the closest multiple of `snap` (snap can only be positive).

### Description

Rounds `value` to the closest multiple of `snap` if snapping is [active](Handles-active.md). Note that snap can only be positive.
